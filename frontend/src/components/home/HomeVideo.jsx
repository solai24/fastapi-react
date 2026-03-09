export default function HomeVideo({ file }) {
    if (!file?.file_url) return null;
    return (
        <>
            <article className="bg-white rounded-2xl shadow p-6 space-y-4">
                <div className="flex justify-between items-start">
                    <div>
                        <h3 className="text-xl font-semibold">FastAPI Media Upload Tutorial</h3>
                        <p className="text-sm text-gray-500">By Solaiman Shaikh • 1 Feb 2026</p>
                    </div>
                    <span className="text-gray-500">🎥</span>
                </div>
                <p className="text-gray-700">Complete walkthrough of audio/video uploads and streaming.</p>
                <video controls className="w-full rounded-xl">
                    <source src={file.file_url} type="video/mp4" />
                </video>
                <div className="flex gap-3">
                    <button className="px-4 py-2 rounded-xl bg-black text-white">Watch</button>
                    <button className="px-4 py-2 rounded-xl border">Like</button>
                </div>
            </article>

        </>
    )
}