import { useEffect, useState } from "react";
import API from "../api/axios";
import { FaTrash } from "react-icons/fa"

function AudioList() {
    const [audios, setAudios] = useState([]);

    const load = async () => {
        fetch("http://localhost:8000/api/v1/media/files?q=audio")
            .then(res => res.json())
            .then(data => setAudios(data));
    };

    useEffect(() => {
        load()
    }, []);

    const remove = async (id) => {
        await API.delete(`/api/v1/media/${id}`);
        load();
    };

    return (
        <div className="p-6">
            <h1 className="text-xl font-bold mb-4">🎧 Audio Library</h1>
            {audios.map(audio => (
                <div key={audio.id} className="mb-4 border p-3 rounded">
                    <h2 className="font-semibold">{audio.original_name}</h2>
                    <audio controls className="w-full mt-2">
                        <source src={audio.file_url} type="audio/mpeg" />
                    </audio>
                    <p className="text-sm text-gray-500">
                        Duration: {audio.duration}
                    </p>
                    <button
                        className="flex justify-end items-center w-full"
                        onClick={() => remove(audio.id)}
                    >
                        <FaTrash />
                    </button>
                </div>
            ))}
        </div>
    );
}

export default AudioList;