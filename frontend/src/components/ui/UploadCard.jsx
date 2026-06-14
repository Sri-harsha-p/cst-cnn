import { Upload } from "lucide-react";

export default function UploadCard({
  file,
  setFile,
  preview
}) {
  return (
    <label
      className="
      border-2 border-dashed
      border-zinc-700
      rounded-xl
      flex flex-col
      items-center
      justify-center
      cursor-pointer
      h-[400px]
      overflow-hidden
      "
    >
      <input
        type="file"
        hidden
        accept="image/*"
        onChange={(e) =>
          setFile(e.target.files[0])
        }
      />

      {preview ? (
        <img
          src={preview}
          className="w-full h-full object-contain"
        />
      ) : (
        <>
          <Upload size={50} />
          <p className="mt-3">
            Upload Connector Image
          </p>
        </>
      )}
    </label>
  );
}