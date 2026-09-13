"use client";
export default function Error({ reset }: { reset: () => void }) {
  return (
    <main className="error-screen">
      <h1>Command center interrupted</h1>
      <p>Reload the interface to restart a clean demonstration session.</p>
      <button className="primary" onClick={reset}>
        Reload command center
      </button>
    </main>
  );
}
