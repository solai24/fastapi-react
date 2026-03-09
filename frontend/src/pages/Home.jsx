import { useEffect, useState } from "react";
import HomeVideo from "../components/home/HomeVideo";
import HomeAudio from "../components/home/HomeAudio";

function Home() {
    const [items, setItems] = useState([]);

    const MEDIA_COMPONENTS = Object.freeze({
        video: HomeVideo,
        audio: HomeAudio,
    });

    const load = async () => {
        const res = await fetch("http://localhost:8000/api/v1/media/files");
        const data = await res.json();
        setItems(data);
    };

    useEffect(() => {
        load();
    }, []);

    const RenderMedia = ({ file }) => {
        const Component = MEDIA_COMPONENTS[file?.file_type];
        if (!Component) return null;
        return <Component file={file} />;
    };

    return (
        <section className="md:col-span-3 space-y-6">
            {items.map(file => (
                <RenderMedia key={file.id} file={file} />
            ))}
        </section>
    );
}

export default Home;