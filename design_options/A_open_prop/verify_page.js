const fs=require('fs'),assert=require('assert'),vm=require('vm');
const html=fs.readFileSync('A_checks.html','utf8');
const fields=Object.fromEntries([...html.matchAll(/id="(\w+)"/g)].map(m=>[m[1],{}]));
const document={getElementById:k=>fields[k],querySelectorAll:()=>[fields.pick,fields.goal,fields.side]};
fields.pick.value='A11w_root';fields.goal.value='2';fields.side.value='0.5';
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],{document});
let n=0;
for(const name of ['A11w_root','A11w_tray','A11nw_root','A11nw_tray']){
  fields.pick.value=name;
  for(const goal of ['0','1','2'])for(const h of ['0','0.25','0.5']){
    fields.goal.value=goal;fields.side.value=h;fields.side.onchange();
    assert(fields.status.innerHTML.includes((h==='0.5'?'6':'0')+' of 24'));
    assert.equal(fields.fit.innerHTML.includes('envelopes fit'),name==='A11w_root'&&goal!=='0');
    assert.equal(fields.chart.innerHTML.match(/<rect /g).length,24);
    assert(!/undefined|NaN/.test(JSON.stringify(fields)));
    n++;
  }
}
console.log(n+' page combinations passed');
