import { useRef, useState } from "react";

export default function Recorder() {
    const videoRef = useRef(null);
    const mediaRecorderRef = useRef(null);
    const chunks = useRef([]);

    const [recording, setRecording] = useState(false);
    const [previewURL, setPreviewURL] = useState(null);
    const [blobData, setBlobData] = useState(null);

    const startRecording = async () => {
        const stream = await navigator.mediaDevices.getUserMedia({
            video: true,
            audio: true,
        });

        videoRef.current.srcObject = stream;

        mediaRecorderRef.current = new MediaRecorder(stream);

        mediaRecorderRef.current.ondataavailable = (e) => {
            chunks.current.push(e.data);
        };

        mediaRecorderRef.current.onstop = () => {
            const blob = new Blob(chunks.current, { type: "video/webm" });
            setBlobData(blob);
            setPreviewURL(URL.createObjectURL(blob));
            chunks.current = [];
        };

        mediaRecorderRef.current.start();
        setRecording(true);
    };

    const stopRecording = () => {
        mediaRecorderRef.current.stop();
        videoRef.current.srcObject.getTracks().forEach((t) => t.stop());
        setRecording(false);
    };

    const uploadRecording = async () => {
        const formData = new FormData();
        formData.append("file", blobData);

        await fetch("http://localhost:8000/upload", {
            method: "POST",
            body: formData,
        });

        alert("Uploaded successfully");
    };

    return (
        <div className="max-w-xl mx-auto mt-10 bg-white p-6 rounded-xl shadow">
            <video ref={videoRef} autoPlay muted className="rounded w-full" />

            {previewURL && (
                <video src={previewURL} controls className="rounded w-full mt-4" />
            )}

            <div className="flex gap-4 mt-4">
                {!recording ? (
                    <button
                        onClick={startRecording}
                        className="bg-green-600 text-white px-4 py-2 rounded"
                    >
                        Start
                    </button>
                ) : (
                    <button
                        onClick={stopRecording}
                        className="bg-red-600 text-white px-4 py-2 rounded"
                    >
                        Stop
                    </button>
                )}

                {blobData && (
                    <button
                        onClick={uploadRecording}
                        className="bg-indigo-600 text-white px-4 py-2 rounded"
                    >
                        Upload
                    </button>
                )}
            </div>
        </div>
    );
}
