from pathlib import Path
p=Path('src/App.tsx')
s=p.read_text(encoding='utf8')
s=s.replace("<h2>مراجعة الإجابات</h2>{pool.map", "<h2>الأداء حسب الموضوع</h2><div className=\"topic-grid\">{[...new Set(pool.map(q=>q.topic))].map(topic=>{const group=pool.filter(q=>q.topic===topic);const n=group.filter(q=>answers[q.id]===q.answer).length;return <div key={topic}><b>{topic}</b><span>{n}/{group.length}</span><i><em style={{width:`${100*n/group.length}%`}}/></i></div>})}</div><h2>مراجعة الإجابات</h2>{pool.map")
s=s.replace("<p>{correct} من {pool.length} صحيحة • {Math.floor(elapsed/60)} دقيقة</p>","<p>{correct} من {pool.length} صحيحة • {Math.floor(elapsed/60)} دقيقة • {pool.length-correct} تحتاج مراجعة</p>")
p.write_text(s,encoding='utf8')
