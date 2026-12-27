import { afterEach, describe, expect, it } from 'vitest';
import { db, deleteTrip, exportTrip, importTrip, uid } from './db';
import type { Trip } from './types';

const trip: Trip = { id: uid(), name: 'Coastal break', origin: 'London', destination: 'Porto', startDate: '2027-06-01', endDate: '2027-06-04', travelers: 2, members:['You','Sam'], type: 'Leisure', interests: ['Food'], pace: 'Balanced', budget: 1200, currency: 'EUR', notes: '', archived: false, createdAt: new Date().toISOString(), updatedAt: new Date().toISOString() };
afterEach(async () => { await db.delete(); await db.open(); });
describe('local trip storage', () => {
  it('exports, imports with new identifiers, and cascades deletion', async () => {
    await db.trips.add(trip);
    await db.activities.add({ id: uid(), tripId: trip.id, day: 1, name: 'Riverside walk', location: 'Ribeira', time: '10:00', duration: 60, cost: 0, category: 'Outdoors', notes: '', source: 'Added by you' });
    const exported = await exportTrip(trip.id);
    const importedId = await importTrip(exported);
    expect(await db.trips.get(importedId)).toMatchObject({ destination: 'Porto', name: 'Coastal break (imported)' });
    expect(await db.activities.where('tripId').equals(importedId).count()).toBe(1);
    await deleteTrip(trip.id);
    expect(await db.activities.where('tripId').equals(trip.id).count()).toBe(0);
  });
  it('rejects invalid imports before writing anything', async () => {
    await expect(importTrip({ trip: { name: 'broken' } })).rejects.toThrow(/not a valid TripEaser export/);
    expect(await db.trips.count()).toBe(0);
  });
});
