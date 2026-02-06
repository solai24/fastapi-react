function SideBar() {
    return (
        <aside class="md:col-span-1 bg-white rounded-2xl shadow p-5 space-y-4">
            <h2 class="font-semibold text-lg">Categories</h2>
            <ul class="space-y-2 text-gray-600">
                <li class="hover:text-black cursor-pointer">🎧 Audio Blogs</li>
                <li class="hover:text-black cursor-pointer">🎥 Video Blogs</li>
                <li class="hover:text-black cursor-pointer">🔥 Trending</li>
                <li class="hover:text-black cursor-pointer">🕒 Latest</li>
            </ul>
        </aside>
    )
}

export default SideBar;