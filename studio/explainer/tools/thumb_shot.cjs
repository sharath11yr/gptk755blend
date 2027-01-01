const {chromium}=require('playwright'),fs=require('fs'),S=__dirname+'/';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']}),p=await b.newPage({viewport:{width:1600,height:900}});p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>m.type()=='error'&&console.log(m.text()));
await p.setContent('<body style="margin:0"></body>');await p.addScriptTag({path:S+'vt.js'});await p.waitForFunction('window.ok',null,{timeout:80000});await p.screenshot({path:S+'thn/vlsi0.jpg',type:'jpeg',quality:96});await b.close()})()
