import { useEffect, useState } from "react";
import API from "../api/axios";
import { FaTrash } from "react-icons/fa"

function VideoList() {
    const [videos, setVideos] = useState([]);
    const load = async () => {
        fetch("http://localhost:8000/api/v1/media/files?q=video")
            .then(res => res.json())
            .then(data => setVideos(data));
    };

    useEffect(() => { load(); }, []);

    const remove = async (id) => {
        await API.delete(`/api/v1/media/${id}`);
        load();
    };

    return (
        <div className="p-6">
            <h1 className="text-xl font-bold mb-4">🎥 Video Library</h1>
            {videos.map(video => (
                <div key={video.id} className="mb-4 border p-3 rounded">
                    <h2 className="font-semibold">{video.title}</h2>
                    <video controls className="w-full rounded-xl">
                        <source src={video.file_url} type="audio/mpeg" />
                    </video>
                    <p className="text-sm text-gray-500">
                        Duration: {video.duration}
                    </p>
                    <button
                        className="flex justify-end items-center w-full"
                        onClick={() => remove(video.id)}> <FaTrash /></button>
                </div>
            ))}
        </div>
    );
}

export default VideoList;