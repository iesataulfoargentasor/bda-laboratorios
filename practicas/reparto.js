// Solo prepara las colecciones del ensayo. Los datos se conservan al repetir.
if (db.hello().msg !== 'isdbgrid' || db.getName() !== 'hotel') throw Error('Se requiere mongos y la base hotel')
const admin = db.getSiblingDB('admin')
const config = db.getSiblingDB('config')
if (admin.runCommand({listShards:1}).shards.length!==2) throw Error('Se requieren dos shards')
if (!config.databases.findOne({_id:'hotel'})) {
  const r=admin.runCommand({enableSharding:'hotel',primaryShard:'trasmiera'})
  if(!r.ok) throw Error(JSON.stringify(r))
}
if (!db.reservas.countDocuments({})) {
  const lines=require('fs').readFileSync('/practicas/reservas_mongo.jsonl','utf8').trim().split(/\r?\n/)
  db.reservas.insertMany(lines.map(l=>EJSON.parse(l)))
}
for(const [nombre,clave] of [['reservas_rango',{hotel:1}],['reservas_hash',{_id:'hashed'}]]) {
  const ns='hotel.'+nombre
  const col=db.getCollection(nombre)
  if(!config.collections.findOne({_id:ns,unsplittable:{$ne:true}})){
    col.createIndex(clave)
    sh.shardCollection(ns,clave)
    if(nombre==='reservas_rango') sh.splitAt(ns,{hotel:'Potes'})
  }
  if(!col.countDocuments({})) col.insertMany(db.reservas.find().toArray())
  if(nombre==='reservas_rango'){
    const uuid=config.collections.findOne({_id:ns}).uuid
    const chunk=config.chunks.findOne({uuid,'min.hotel':'Potes'})
    if(!chunk) throw Error('Falta el corte en Potes')
    print('Antes del traslado',chunk.shard)
    if(chunk.shard!=='liebana') sh.moveChunk(ns,{hotel:'Potes'},'liebana')
    const reparto=config.chunks.find({uuid},{min:1,shard:1}).toArray()
    printjson(reparto)
    if(new Set(reparto.map(c=>c.shard)).size!==2) throw Error('Revisad la ubicación de los rangos')
  }
}
