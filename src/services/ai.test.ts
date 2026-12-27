import{describe,expect,it}from'vitest';import{itineraryResult}from'./ai';
describe('AI itinerary output validation',()=>{it('rejects invalid untrusted model output',()=>{expect(itineraryResult.safeParse({days:[{day:1,summary:'x',activities:[{name:'A',time:'late',estimated_cost:-50}]}],caveat:''}).success).toBe(false);});});
