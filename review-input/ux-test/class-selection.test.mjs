import test from 'node:test';
import assert from 'node:assert/strict';
import {currentJourneyData,companiesForLayer} from '../../docs/energi-konkurrence/v19-review/assets/js/journey-companies.mjs';

test('AI examples use the selected fund, including different ownership and ranking',()=>{
 const old=globalThis.window;
 const ids={US84615Q1031:{slug:'spacex'},US5949181045:{slug:'microsoft'}};
 const companies={spacex:{navn:'SpaceX'},microsoft:{navn:'Microsoft'}};
 let selected='pmindi';
 globalThis.window={NDI_FUND:{get:()=>selected},DAGENS_TAL:{selskaber:companies},NDI_LIVE:{identities:ids,files:{'data.json':{positionsAsOf:'2026-12-04',funds:[
  {id:'pmindi',positions:[{isin:'US84615Q1031',weight:7},{isin:'US5949181045',weight:1}]},
  {id:'pmindiakk',positions:[{isin:'US5949181045',weight:4}]}
 ]}}}};
 try{
  let result=currentJourneyData();assert.equal(result.p.beholdning.positioner[0].andel,7);
  selected='pmindiakk';result=currentJourneyData();
  assert.equal(result.p.beholdning.positioner.length,1);
  assert.equal(result.p.beholdning.positioner[0].slug,'microsoft');
  assert.equal(companiesForLayer('ai-use',result.p.beholdning.positioner,companies)[0].andel,4);
  selected='missing';assert.equal(currentJourneyData().p,null);
 }finally{globalThis.window=old}
});
