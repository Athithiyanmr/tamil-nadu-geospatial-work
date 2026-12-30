import pyarrow.dataset as ds,pyarrow.fs as fs,pyarrow.compute as pc,pyarrow.parquet as pq
S=fs.S3FileSystem(anonymous=True,region='us-west-2')
d=ds.dataset('overturemaps-us-west-2/release/2026-12-16.0/theme=divisions/type=division/',filesystem=S,format='parquet')
f=(pc.field('bbox','xmin')>76.6)&(pc.field('bbox','xmin')<80.5)&(pc.field('bbox','ymin')>8)&(pc.field('bbox','ymin')<13.4)&(pc.field('country')=='IN')
t=d.to_table(columns={'name':pc.field('names','primary'),'subtype':pc.field('subtype'),'cls':pc.field('class'),'x':pc.field('bbox','xmin'),'y':pc.field('bbox','ymin'),'common':pc.field('names','common')},filter=f)
pq.write_table(t,'places.parquet');print(t.num_rows,t.group_by(['subtype','cls']).aggregate([('name','count')]).to_pylist())
