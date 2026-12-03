const test=require('node:test'),assert=require('node:assert/strict');
const {createControlVisibility}=require('../web/controls.js');
function setup(){let state, pending=null;const c=createControlVisibility({render:s=>state=s,schedule:(fn,ms)=>{assert.equal(ms,3000);pending=fn;return 1},cancel:()=>pending=null});return {c,state:()=>state,has:()=>!!pending,tick:()=>{const f=pending;pending=null;f?.()}}}
test('locked controls remain visible',()=>{const x=setup();x.c.configure({eligible:true});assert.equal(x.has(),false);assert.equal(x.state().hidden,false)});
test('unlock hides after 3 seconds and movement reveals',()=>{const x=setup();x.c.configure({eligible:true,locked:false});assert.equal(x.state().floating,true);x.tick();assert.equal(x.state().hidden,true);x.c.wake();assert.equal(x.state().hidden,false);assert.equal(x.has(),true)});
test('fullscreen auto-hides regardless of lock, exit restores lock',()=>{const x=setup();x.c.configure({eligible:true,fullscreen:true});x.tick();assert.equal(x.state().hidden,true);x.c.configure({fullscreen:false});assert.equal(x.state().hidden,false);assert.equal(x.has(),false)});
test('drag and keyboard hold prevent hiding until released',()=>{const x=setup();x.c.configure({eligible:true,locked:false,held:true});assert.equal(x.has(),false);x.c.configure({held:false});x.tick();assert.equal(x.state().hidden,true)});
test('empty player stays visible',()=>{const x=setup();x.c.configure({locked:false});assert.equal(x.has(),false);x.c.configure({eligible:true});x.tick();x.c.configure({eligible:false});assert.equal(x.state().hidden,false)});
