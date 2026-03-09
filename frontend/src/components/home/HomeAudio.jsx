export default function HomeAudio({ file }) {
    if (!file?.file_url) return null;

    return (
        <>
            <article className="bg-white rounded-2xl shadow p-6 space-y-4">
                <div className="flex justify-between items-start">
                    <div>
                        <h3 className="text-xl font-semibold">Daily Tech Podcast – Episode 1</h3>
                        <p className="text-sm text-gray-500">By Solaiman Shaikh • 2 Feb 2026</p>
                    </div>
                    <span className="text-gray-500">🎧</span>
                </div>
                <p className="text-gray-700">A short discussion on FastAPI, React, and real-world backend design.</p>
                <audio controls className="w-full">
                    <source src={file.file_url} type="audio/mpeg" />
                </audio>
                <div className="flex gap-3">
                    <button className="px-4 py-2 rounded-xl bg-black text-white">Read More</button>
                    <button className="px-4 py-2 rounded-xl border">Like</button>
                </div>
            </article>
        </>
    )
}