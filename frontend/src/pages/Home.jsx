function Home() {
    return (
        <section class="md:col-span-3 space-y-6">

            <article class="bg-white rounded-2xl shadow p-6 space-y-4">
                <div class="flex justify-between items-start">
                    <div>
                        <h3 class="text-xl font-semibold">Daily Tech Podcast – Episode 1</h3>
                        <p class="text-sm text-gray-500">By Solaiman Shaikh • 2 Feb 2026</p>
                    </div>
                    <span class="text-gray-500">🎧</span>
                </div>
                <p class="text-gray-700">A short discussion on FastAPI, React, and real-world backend design.</p>
                <audio controls class="w-full">
                    <source src="http://localhost:8000/media/sample.mp3" type="audio/mpeg" />
                </audio>
                <div class="flex gap-3">
                    <button class="px-4 py-2 rounded-xl bg-black text-white">Read More</button>
                    <button class="px-4 py-2 rounded-xl border">Like</button>
                </div>
            </article>

            <article class="bg-white rounded-2xl shadow p-6 space-y-4">
                <div class="flex justify-between items-start">
                    <div>
                        <h3 class="text-xl font-semibold">FastAPI Media Upload Tutorial</h3>
                        <p class="text-sm text-gray-500">By Solaiman Shaikh • 1 Feb 2026</p>
                    </div>
                    <span class="text-gray-500">🎥</span>
                </div>
                <p class="text-gray-700">Complete walkthrough of audio/video uploads and streaming.</p>
                <video controls class="w-full rounded-xl">
                    <source src="http://localhost:8000/media/sample.mp4" type="video/mp4" />
                </video>
                <div class="flex gap-3">
                    <button class="px-4 py-2 rounded-xl bg-black text-white">Watch</button>
                    <button class="px-4 py-2 rounded-xl border">Like</button>
                </div>
            </article>

        </section>
    )
}

export default Home;