// The whole game server, run inside the page: the same service and HTTP handler
// as production, on an in-memory store. Every /api call the client makes is
// answered here, so the clone needs no server and touches no real data.
import rawBank from "../../data/bank.json";
import rawOverrides from "../../data/daily-overrides.json";
import rawSchedule from "../../data/schedule.json";
import rawHunts from "../../data/hunts.json";
import { createHunt, prepareHunts } from "../../src/hunt.js";
import { createService, prepareBank, prepareOverrides } from "../../src/service.js";
import { createHandler } from "../../src/http.js";
import { createFileStore } from "../../src/store/file.js";

const bank = prepareBank(rawBank);
const store = createFileStore(null); // null path: memory only
const scheduled = (rawSchedule.days || []).map((d) => ({ date: d.date, ids: d.ids, resetPlays: false }));
const service = createService({ store, bank, overrides: prepareOverrides([...scheduled, ...rawOverrides], bank) });
const hunt = createHunt({ store, hunts: prepareHunts(rawHunts), today: service.today });
const handle = createHandler({ service, store, hunt, rateLimit: 1e9, assets: async () => new Response("", { status: 404 }) });

const realFetch = window.fetch.bind(window);
window.fetch = (input, init) => {
  const url = typeof input === "string" ? input : input.url;
  if (url.startsWith("/api/")) return handle(new Request(`https://honeydle.preview${url}`, init), { ip: "preview" });
  return realFetch(input, init);
};
