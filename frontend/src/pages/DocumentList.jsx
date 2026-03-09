import { useEffect, useState } from "react";

function DocumentList() {
    const [documents, setDocuments] = useState([]);

    useEffect(() => {
        fetch("http://localhost:8000/api/v1/media/files?q=document")
            .then(res => res.json())
            .then(data => setDocuments(data));
    }, []);

    return (
        <div className="p-6">
            <h1 className="text-xl font-bold mb-4">Document Library</h1>
            {documents.map(document => (
                <div key={document.id} className="mb-4 border p-3 rounded">
                    <h2 className="font-semibold">{document.title}</h2>
                    <audio controls className="w-full mt-2">
                        <source src={document.file_url} type="audio/mpeg" />
                    </audio>
                    <p className="text-sm text-gray-500">
                        Duration: {document.duration}
                    </p>
                </div>
            ))}
        </div>
    );
}

export default DocumentList;