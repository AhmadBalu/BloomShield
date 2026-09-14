import { strict as assert } from "node:assert";
import { test } from "node:test";
import { DEMO, FRAMES, riskLevel } from "../src/data/scenario";
import {
  canAuthorize,
  dutyStage,
  initialReplay,
  replayReducer,
} from "../src/lib/replay";
import { classifyFreshness, getSnapshot } from "../src/services/providers";
function atRecommendation() {
  let s = initialReplay();
  for (let i = 0; i < 6; i++) s = replayReducer(s, { type: "STEP" });
  return s;
}
test("calm demo initial state never claims to be live", () => {
  const state = initialReplay(),
    data = getSnapshot(state);
  assert.equal(state.playing, false);
  assert.equal(data.risk.data?.level, "NORMAL");
  assert.equal(data.buoy.status, "DEMO");
  assert.equal(data.satellite.status, "DEMO");
  assert.equal(data.bloom, null);
});
test("tick, step and play cannot bypass the authorization gate", () => {
  let s = atRecommendation();
  assert.equal(canAuthorize(s), true);
  for (let i = 0; i < 100; i++)
    for (const type of ["TICK", "STEP", "PLAY"] as const)
      s = replayReducer(s, { type });
  assert.equal(s.stage, 6);
  assert.equal(s.treatment, "idle");
  assert.equal(s.authorizedAt, null);
  assert.equal(s.playing, false);
  assert.deepEqual(
    replayReducer(s, { type: "AUTHORIZE", acknowledged: false }),
    s,
  );
});
test("only an acknowledged recommendation can start a cycle", () => {
  const baseline = initialReplay();
  assert.deepEqual(
    replayReducer(baseline, { type: "AUTHORIZE", acknowledged: true }),
    baseline,
  );
  const s = replayReducer(atRecommendation(), {
    type: "AUTHORIZE",
    acknowledged: true,
  });
  assert.equal(s.stage, 7);
  assert.equal(s.treatment, "active");
  assert.ok(s.authorizedAt);
  assert.equal(dutyStage(s), "PULSE ON");
  assert.equal(
    s.events.filter((e) => e.message.includes("explicitly authorized")).length,
    1,
  );
  assert.deepEqual(
    replayReducer(s, { type: "AUTHORIZE", acknowledged: true }),
    s,
  );
});
test("duty cycle transitions to rest and settles through warning and watch to normal", () => {
  let s = replayReducer(atRecommendation(), {
    type: "AUTHORIZE",
    acknowledged: true,
  });
  for (let i = 0; i < 4; i++) s = replayReducer(s, { type: "TICK" });
  assert.equal(dutyStage(s), "REST / SENSING");
  const stages = new Set<number>();
  for (let i = 0; i < 32; i++) {
    s = replayReducer(s, { type: "TICK" });
    stages.add(s.stage);
  }
  assert.deepEqual([...stages], [7, 8, 9, 10]);
  assert.equal(s.treatment, "completed");
  assert.equal(s.playing, false);
  assert.equal(s.treatmentElapsed, 36);
  const data = getSnapshot(s);
  assert.equal(data.risk.data?.level, "NORMAL");
  assert.equal(data.bloom, null);
  assert.equal(data.satellite.data?.chlorophyll, 21.7);
  assert.equal(
    data.satellite.observedAt,
    getSnapshot(atRecommendation()).satellite.observedAt,
  );
});
test("emergency stop immediately latches off; playback cannot resume treatment", () => {
  let s = replayReducer(atRecommendation(), {
    type: "AUTHORIZE",
    acknowledged: true,
  });
  s = replayReducer(s, { type: "TICK" });
  s = replayReducer(s, { type: "STOP" });
  const score = getSnapshot(s).risk.data?.score;
  const elapsed = s.treatmentElapsed;
  for (const type of ["PLAY", "TICK", "STEP"] as const)
    s = replayReducer(s, { type });
  assert.equal(s.treatment, "stopped");
  assert.equal(s.playing, false);
  assert.equal(s.treatmentElapsed, elapsed);
  assert.equal(getSnapshot(s).risk.data?.score, score);
  assert.equal(dutyStage(s), "STANDBY");
  assert.ok(s.events.at(-1)?.message.includes("EMERGENCY STOP"));
});
test("restart atomically resets data, clock, events, geometry and authorization", () => {
  let s = replayReducer(atRecommendation(), {
    type: "AUTHORIZE",
    acknowledged: true,
  });
  s = replayReducer(s, { type: "STEP" });
  s = replayReducer(s, { type: "RESTART" });
  assert.deepEqual(s, initialReplay());
  assert.equal(getSnapshot(s).bloom, null);
  assert.equal(s.events.length, 1);
});
test("live mode empties every source and blocks actuation and demo stepping", () => {
  let s = replayReducer(atRecommendation(), { type: "MODE", mode: "live" });
  for (const action of [
    { type: "PLAY" },
    { type: "STEP" },
    { type: "AUTHORIZE", acknowledged: true },
  ] as const)
    s = replayReducer(s, action);
  const data = getSnapshot(s);
  assert.equal(data.buoy.status, "UNAVAILABLE");
  assert.equal(data.buoy.data, null);
  assert.equal(data.satellite.data, null);
  assert.equal(data.risk.data, null);
  assert.equal(data.bloom, null);
  assert.equal(data.history.oxygen.length, 0);
  assert.equal(s.treatment, "idle");
  assert.equal(s.events.length, 0);
});
test("automatic playback pauses at recommendation at all speeds; pause freezes clock", () => {
  for (const speed of [1, 2, 4] as const) {
    let s = replayReducer(initialReplay(), { type: "SPEED", speed });
    s = replayReducer(s, { type: "PLAY" });
    for (let i = 0; i < 80; i++) s = replayReducer(s, { type: "TICK" });
    assert.equal(s.stage, 6);
    assert.equal(s.playing, false);
    assert.equal(s.treatment, "idle");
  }
  let s = replayReducer(initialReplay(), { type: "PLAY" });
  s = replayReducer(s, { type: "PAUSE" });
  assert.deepEqual(replayReducer(s, { type: "TICK" }), s);
});
test("freshness uses observation timestamps and does not relabel missing data as live", () => {
  const now = Date.parse(DEMO.start);
  assert.equal(classifyFreshness(null, now, 1000), "UNAVAILABLE");
  assert.equal(classifyFreshness("invalid", now, 1000), "UNAVAILABLE");
  assert.equal(classifyFreshness(DEMO.start, now + 800, 1000), "LIVE");
  assert.equal(classifyFreshness(DEMO.start, now + 1001, 1000), "STALE");
});
test("risk bands and scenario peak are coherent", () => {
  assert.deepEqual([14, 32, 64, 89].map(riskLevel), [
    "NORMAL",
    "WATCH",
    "WARNING",
    "CRITICAL",
  ]);
  assert.equal(Math.max(...FRAMES.map((f) => f.risk)), DEMO.peakRisk);
});

test("authorized treatment shrinks in place on every tick and clears completely", () => {
  let s = replayReducer(atRecommendation(), {
    type: "AUTHORIZE",
    acknowledged: true,
  });
  const original = getSnapshot(s).bloom!;
  let previous = original.areaKm2;
  for (let i = 1; i < DEMO.treatmentSeconds; i++) {
    s = replayReducer(s, { type: "TICK" });
    const bloom = getSnapshot(s).bloom!;
    assert.deepEqual(bloom.center, original.center);
    assert.equal(bloom.distanceKm, original.distanceKm);
    assert.ok(bloom.areaKm2 < previous);
    assert.ok(bloom.radiusKm > 0 && bloom.intensity! > 0);
    previous = bloom.areaKm2;
  }
  s = replayReducer(s, { type: "TICK" });
  assert.equal(getSnapshot(s).bloom, null);
});

test("pause and emergency stop preserve the partially cleared footprint", () => {
  let s = replayReducer(atRecommendation(), {
    type: "AUTHORIZE",
    acknowledged: true,
  });
  for (let i = 0; i < 9; i++) s = replayReducer(s, { type: "TICK" });
  const bloom = getSnapshot(s).bloom;
  s = replayReducer(s, { type: "PAUSE" });
  assert.deepEqual(
    getSnapshot(replayReducer(s, { type: "TICK" })).bloom,
    bloom,
  );
  s = replayReducer(s, { type: "STOP" });
  for (const type of ["PLAY", "TICK", "STEP"] as const)
    s = replayReducer(s, { type });
  assert.deepEqual(getSnapshot(s).bloom, bloom);
});
