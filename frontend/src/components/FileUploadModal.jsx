import { useState } from "react";

function FileUploadModal({ onSuccess }) {
    const [isOpen, setIsOpen] = useState(false);
    const [file, setFile] = useState(null);

    const handleFileChange = (e) => {
        setFile(e.target.files[0]);
    };

    const handleUpload = async () => {
        if (!file) {
            alert("Please select a file");
            return;
        }

        const formData = new FormData();
        formData.append("file", file);

        try {
            await fetch("http://localhost:8000/api/v1/media/upload", {
                method: "POST",
                body: formData,
            });
        } catch (err) {
            alert(err.response?.data?.detail || "Error");
        } finally {
            setIsOpen(false);
            onSuccess();
        }
    };

    return (
        <>
            <button
                onClick={() => setIsOpen(true)}
                className="px-4 py-2 rounded-xl bg-black text-white">Upload</button>

            {isOpen && (
                <div className="fixed inset-0 bg-black/50 flex items-center justify-center">
                    <div className="bg-white p-6 rounded-lg w-96">
                        <h2 className="text-lg font-bold mb-4">Upload File</h2>

                        <input type="file" onChange={handleFileChange} />

                        <div className="flex justify-end gap-2 mt-4">
                            <button
                                className="px-4 py-2 bg-gray-300 rounded"
                                onClick={() => setIsOpen(false)}
                            >
                                Cancel
                            </button>
                            <button
                                className="px-4 py-2 bg-blue-600 text-white rounded"
                                onClick={handleUpload}
                            >
                                Upload
                            </button>
                        </div>
                    </div>
                </div>
            )}
        </>
    );
}

export default FileUploadModal;