import ModelViewer from "./ModelViewer";

const RANK_LABELS = ["", "BEST MATCH", "2ND", "3RD"];

export default function PredictionPanel({ prediction, isTop }) {
  const { rank, className, confidence } = prediction;
  const pct = (confidence * 100).toFixed(2);

  return (
    <div
      className={`
        border rounded flex flex-col overflow-hidden
        ${isTop
          ? "border-amber-500/50 shadow-[0_0_0_1px_rgba(245,158,11,0.15)]"
          : "border-zinc-800"
        }
      `}
    >
      {/* Card header */}
      <div
        className={`
          px-4 py-3 flex items-center justify-between
          ${isTop ? "bg-amber-400/[0.07]" : "bg-zinc-900"}
          border-b ${isTop ? "border-amber-500/30" : "border-zinc-800"}
        `}
      >
        <div className="flex items-center gap-2">
          <span
            className={`
              text-[10px] font-bold tracking-[0.18em] px-2 py-0.5
              ${isTop
                ? "bg-amber-400 text-black"
                : "bg-zinc-800 text-white"
              }
            `}
          >
            {RANK_LABELS[rank]}
          </span>
          <span className="text-[10px] text-white tabular-nums">#{rank}</span>
        </div>

        {/* Confidence badge */}
        <div className="flex items-center gap-1.5">
          <span
            className={`text-sm font-bold tabular-nums ${isTop ? "text-amber-400" : "text-white"}`}
          >
            {pct}%
          </span>
        </div>
      </div>

      {/* 3D Viewer */}
      <div className="bg-zinc-950 flex-1">
        <ModelViewer modelName={className} compact />
      </div>

      {/* Footer: class name + confidence bar */}
      <div className={`px-4 py-3 space-y-2 border-t ${isTop ? "border-amber-500/30 bg-amber-400/[0.04]" : "border-zinc-800 bg-zinc-900"}`}>
        <p className="text-xs font-mono text-zinc-200 truncate" title={className}>
          {className}
        </p>
        {/* Confidence bar */}
        <div className="h-1 rounded-full bg-zinc-800 overflow-hidden">
          <div
            className={`h-full rounded-full transition-all duration-700 ${isTop ? "bg-amber-400" : "bg-zinc-500"}`}
            style={{ width: `${pct}%` }}
          />
        </div>
        <div className="flex justify-between text-[10px] text-white tabular-nums">
          <span>0%</span>
          <span>100%</span>
        </div>
      </div>
    </div>
  );
}
