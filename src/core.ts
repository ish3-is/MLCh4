export const divide=(a:number,b:number)=>b===0?0:a/b
export const sigmoid=(z:number)=>1/(1+Math.exp(-z))
export const predictClass=(p:number)=>p>=0.5?1:0
export const cost=(y:0|1,h:number)=>-(y*Math.log(Math.max(h,1e-10))+(1-y)*Math.log(Math.max(1-h,1e-10)))
export function metrics(tp:number,tn:number,fp:number,fn:number){const precision=divide(tp,tp+fp),recall=divide(tp,tp+fn);return{accuracy:divide(tp+tn,tp+tn+fp+fn),precision,recall,f1:divide(2*precision*recall,precision+recall)}}
export function score(correct:number,total:number){return Math.round(100*divide(correct,total))}
export function remaining(deadline:number,now:number){return Math.max(0,Math.ceil((deadline-now)/1000))}
export function loadProgress(storage:Pick<Storage,'getItem'>){try{return JSON.parse(storage.getItem('mlch4')||'{}')}catch{return{}}}
