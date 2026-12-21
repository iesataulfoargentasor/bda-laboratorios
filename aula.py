"""Lanzador de aula. Solo requiere Python 3.9+ y Docker Compose v2."""
import argparse
import os
import subprocess as sp
import sys
import time
from pathlib import Path

os.chdir(Path(__file__).resolve().parent)
os.environ.pop("COMPOSE_PROFILES", None)
vectoriales = ("ut2-vectorial", "ut2-retrieval", "ut3-vectorial")
perfiles = ("ut2-hadoop", "ut2-distribuido", "ut2-mongo", "ut2-replicas",
            "ut2-sharding", "ut3-integridad", "ut3-migracion") + vectoriales
cli = argparse.ArgumentParser(description=__doc__)
cli.add_argument("accion", choices=["iniciar", "probar", "estado", "parar", "validar"])
cli.add_argument("perfil", nargs="?", choices=perfiles)
args = cli.parse_args()
p = args.perfil
if not p and args.accion in ["iniciar", "probar"]:
    cli.error("Elige un perfil")
base = ["docker", "compose", "-p", "bda-laboratorios", "-f", "compose.yaml", "--profile"]

def dc(*cmd, leer=False, perfil=None):
    r = sp.run(base+[perfil or p or "*", *cmd], check=True, text=True,
               encoding="utf-8", errors="replace", stdout=sp.PIPE if leer else None)
    return (r.stdout or "").strip()

def ejecutar(n, *cmd, **kw):
    return dc("exec", "-T", n, *cmd, **kw)

def esperar(n, cmd, texto):
    print("Esperando", n, texto, flush=True)
    for _ in range(60):
        r = sp.run(base+[p,"exec","-T",n,*cmd], stdout=sp.PIPE, stderr=sp.STDOUT,
                   encoding="utf-8",errors="replace",timeout=75)
        if not r.returncode and texto in r.stdout:
            return
        time.sleep(3)
    raise SystemExit(n+" no está listo. Última respuesta\n"+r.stdout[-700:])

def iniciar_hdfs(nn, nodos):
    # Los volúmenes recién creados pueden pertenecer a root en Linux.
    def shell(n, cmd, root=False):
        return dc("run","--rm","--no-deps",*(["--user","0"] if root else []),
                  "--entrypoint","bash",n,"-ec",cmd,leer=True)
    rutas = {n:"/tmp/hadoop-root/dfs/"+("name" if n==nn else "data") for n in [nn]+nodos}
    uid = shell(nn,"id -u")
    gid = shell(nn,"id -g")
    if not uid.isdigit() or not gid.isdigit():
        raise SystemExit("No se pudo determinar el usuario de Hadoop.")
    for n,ruta in rutas.items():
        shell(n,f'cd {ruta}; if [ -z "$(ls -A)" ]; then chown {uid}:{gid} .; fi',True)
    ruta = rutas[nn]
    if shell(nn,f'test -w {ruta}; if [ -s {ruta}/current/VERSION ]; then echo listo; fi') != "listo":
        for n,ruta in rutas.items():
            shell(n,f'cd {ruta}; contenido=$(ls -A); test -z "$contenido" || exit 23',True)
        dc("run","--rm","--no-deps",nn,"hdfs","namenode","-format","-nonInteractive")

def mongo(n, js, db="admin"):
    return ejecutar(n,"mongosh","--quiet",db,"--eval",js,leer=True)

def script(n, archivo, db="admin"):
    ejecutar(n,"mongosh","--quiet",db,"/practicas/"+archivo+".js")

def replicar(n, archivo):
    if mongo(n,'db.hello().setName || "sin-configurar"') == "sin-configurar":
        script(n,archivo)
    esperar(n,["mongosh","--quiet","--eval","db.hello().primary"],":27017")

def inicio(servicios):
    if p in vectoriales:
        dc("up","-d","--build")
        esperar("mongo",["mongosh","--quiet","--eval","db.runCommand({ping:1}).ok"],"1")
        esperar("vectores",["python","-c","import urllib.request as u;print(u.urlopen('http://qdrant:6333/readyz', timeout=5).status)"],"200")
        ejecutar("vectores","python","/practicas/motor_vectorial.py","preparar")
        return
    if "namenode" in servicios:
        dc("build","namenode")
        iniciar_hdfs("namenode",sorted(n for n in servicios if n.startswith("datanode")))
        if "destino" in servicios:
            iniciar_hdfs("destino",["archivo"])
        dc("up","-d")
        for nn in ["namenode","destino"]:
            if nn in servicios:
                cantidad = 3 if p=="ut3-integridad" else 1
                esperar(nn,["hdfs","dfsadmin","-report"],f"Live datanodes ({cantidad})")
                ejecutar(nn,"timeout","180","hdfs","dfsadmin","-safemode","wait")
        esperar("resourcemanager",["yarn","node","-list"],"Total Nodes:"+("2" if "nodemanager2" in servicios else "1"))
        return
    dc("up","-d","--build")
    for n in sorted(servicios-{"cuaderno","recepcion"}):
        esperar(n,["mongosh","--quiet","--eval","db.runCommand({ping:1}).ok"],"1")
    if p=="ut2-mongo":
        for col,f in [("reservas","reservas_mongo"),("opiniones","opiniones")]:
            if mongo("mongo",f"db.{col}.countDocuments({{}})","hotel")=="0":
                ejecutar("mongo","mongoimport","--db","hotel","--collection",col,
                         "--stopOnError","--file","/practicas/"+f+".jsonl")
    elif p=="ut2-replicas":
        replicar("rs-laredo","iniciar-rs")
    else:
        for n,f in [("cfg-santander","cfg"),("trasmiera-a","trasmiera"),("liebana-a","liebana")]:
            replicar(n,"iniciar-"+f)
        dc("up","-d","recepcion")
        esperar("recepcion",["mongosh","--quiet","--eval","db.hello().msg"],"isdbgrid")
        script("recepcion","anadir-shards")

def prueba():
    if p in vectoriales:
        ejecutar("vectores","python","/practicas/motor_vectorial.py",p)
    elif p=="ut2-mongo":
        script("mongo","comprobar_consultas","hotel")
        ejecutar("cuaderno","env","HOTEL_MONGO_URI=mongodb://mongo:27017","python","/practicas/parte_gerencia.py")
    elif p=="ut2-replicas":
        ejecutar("cuaderno","env","HOTEL_MONGO_URI=mongodb://rs-laredo:27017,rs-potes:27017,rs-noja:27017/?replicaSet=hotelrs",
                 "python","/practicas/comprobar_transaccion.py")
    elif p=="ut2-sharding":
        script("recepcion","reparto","hotel")
        script("recepcion","comprobar-particiones","hotel")
    else:
        ejecutar("namenode","bash","/practicas/ensayo.sh",p)

def main():
    if args.accion=="validar":
        for nombre in perfiles:
            print(nombre,dc("config","--services",perfil=nombre,leer=True).splitlines())
        return
    if args.accion=="parar":
        dc("stop")
    elif args.accion=="estado":
        dc("ps","-a")
    elif args.accion=="probar":
        prueba()
    else:
        servicios=set(dc("config","--services",leer=True).splitlines())
        activos=set(dc("ps","--services","--status","running",perfil="*",leer=True).splitlines())
        if activos-servicios:
            raise SystemExit("Hay otro escenario activo. Guarda el trabajo y ejecuta python aula.py parar")
        inicio(servicios)
        print("Listo. Comprueba el resultado con python aula.py probar",p)

try:
    main()
except (sp.CalledProcessError,sp.TimeoutExpired,FileNotFoundError) as error:
    print(error,file=sys.stderr)
    sys.exit("Revisa Docker y los registros con docker compose --profile \"*\" logs --tail 40. Conserva los volúmenes.")
