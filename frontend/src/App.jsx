import { useState } from "react";
import UploadCard from "./components/ui/UploadCard";
import PredictionPanel from "./components/ui/PredictionPanel";
import ModelViewer from "./components/ui/ModelViewer";

export default function App() {
  const [file, setFile] = useState(null);
  const [preview, setPreview] = useState(null);
  const [predictions, setPredictions] = useState(null);
  const [loading, setLoading] = useState(false);
  const [processingTime, setProcessingTime] = useState(null);

  function handleFileChange(f) {
    setFile(f);
    setPredictions(null);
    setProcessingTime(null);
    if (f) setPreview(URL.createObjectURL(f));
    else setPreview(null);
  }

  async function runPrediction() {
    if (!file) return;
    setLoading(true);
    setPredictions(null);
    try {
      const form = new FormData();
      form.append("file", file);
      const res = await fetch("http://localhost:8000/api/predict", {
        method: "POST",
        body: form,
      });
      const data = await res.json();
      setPredictions(data.predictions);
      setProcessingTime(data.processingTime);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  }

  const hasPredictions = predictions && predictions.length > 0;

  return (
    <div className="min-h-screen bg-zinc-950 text-white font-mono">

      {/* Header */}
      <header className="border-b border-zinc-800 px-8 py-4 flex items-center justify-between">
        <div className="flex items-center gap-3">
          <div className="w-2 h-2 rounded-full bg-amber-400 animate-pulse" />
          <span className="text-xs tracking-[0.25em] text-white uppercase">
            Connector AI Inspector
          </span>
       
        </div>
        {processingTime && (
          <span className="text-xs text-white tabular-nums">
            {/* infer: <span className="text-amber-400">{(processingTime * 1000).toFixed(0)}ms</span> */}
          </span>
        )}
      </header>

      <div className="px-8 py-8 max-w-[1600px] mx-auto space-y-8">

        {/* Top row: upload + input info */}
        <div className="grid grid-cols-[420px_1fr] gap-6">

          {/* Upload zone */}
          <div className="space-y-3">
            <p className="text-[10px] tracking-[0.2em] text-white uppercase">Input Image</p>
            <UploadCard file={file} setFile={handleFileChange} preview={preview} />
            <button
              onClick={runPrediction}
              disabled={!file || loading}
              className="w-full py-3 text-xs tracking-[0.2em] uppercase font-semibold
                border border-amber-500/60 text-amber-400
                hover:bg-amber-400/10 hover:border-amber-400
                disabled:opacity-30 disabled:cursor-not-allowed
                transition-all duration-150"
            >
              {loading ? (
                <span className="flex items-center justify-center gap-2">
                  <span className="inline-block w-3 h-3 border border-amber-400 border-t-transparent rounded-full animate-spin" />
                  Running inference...
                </span>
              ) : (
                "Run CNN Prediction"
              )}
            </button>
          </div>

     
        </div>

        {/* Results: 3-panel grid */}
        {hasPredictions && (
          <div className="space-y-3">
            <div className="flex items-center gap-3">
              <p className="text-[10px] tracking-[0.2em] text-white uppercase">
                Prediction Results
              </p>
              <div className="flex-1 h-px bg-zinc-800" />
              <span className="text-[10px] text-white">top-3 / softmax</span>
            </div>
            <div className="grid grid-cols-3 gap-4">
              {predictions.map((pred) => (
                <PredictionPanel
                  key={pred.rank}
                  prediction={pred}
                  isTop={pred.rank === 1}
                />
              ))}
            </div>
          </div>
        )}

        {/* Empty state */}
        {!hasPredictions && !loading && (
          <div className="border border-dashed border-zinc-800 rounded p-16 text-center">
            <p className="text-[10px] tracking-[0.2em] text-white not-last:uppercase">
              Awaiting inference
            </p>
            <p className="text-xs text-white mt-2">
              Upload an image and run prediction to see results
            </p>
          </div>
        )}
      </div>
    </div>
  );
}
