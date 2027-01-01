const fs=require('fs'),vm=require('vm');
const pages=fs.readFileSync(__dirname+'/checks_A2.html','utf8');
const elems={};
for(const name of ['layout','lift','swirl','loss','angle','force','margin','trim','loads','fit'])elems[name]={value:0,add(){}};
const env={document:{getElementById:id=>elems[id]},Option:class {}};
vm.runInNewContext(pages.split('<script>')[1].split('</script>')[0],env);
let n=0;
for(let i=0;i<40;i++){
  elems.layout.value=8*Math.floor(i/8);elems.lift.value=i&4;elems.swirl.value=i&2;elems.loss.value=i&1;
  env.show(); if(!/PASS|FAIL/.test(elems.trim.innerHTML))throw Error('trim'); n++}
for(let i=0;i<72;i++){
  elems.angle.value=i%24;elems.force.value=i-i%24;env.show();if(elems.loads.innerText.includes('NaN'))throw Error('force');n++}
for(let i=0;i<5;i++){
  elems.margin.value=i;env.show();if(!elems.fit.innerText.includes('Minimum gap -'))throw Error('fit');n++}
console.log(n,'data views exercised')