"use client";
import { useEffect, useMemo, useReducer } from "react";
import { initialReplay, replayReducer } from "@/lib/replay";
import { getSnapshot } from "@/services/providers";
export function useOperations() {
  const [state, dispatch] = useReducer(replayReducer, undefined, () =>
    initialReplay(),
  );
  useEffect(() => {
    if (!state.playing) return;
    const timer = setInterval(() => dispatch({ type: "TICK" }), 1000);
    return () => clearInterval(timer);
  }, [state.playing]);
  const snapshot = useMemo(() => getSnapshot(state), [state]);
  return { state, snapshot, dispatch };
}
