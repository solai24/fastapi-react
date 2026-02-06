function Header() {
    return (
        <header class="bg-white shadow-sm sticky top-0 z-50">
            <div class="max-w-7xl mx-auto px-6 py-4 flex justify-between items-center">
                <h1 class="text-2xl font-bold">🎙️ MediaBlog</h1>
                <nav class="space-x-6 hidden md:block">
                    <a href="#" class="text-gray-600 hover:text-black">Home</a>
                    <a href="#" class="text-gray-600 hover:text-black">Audio</a>
                    <a href="#" class="text-gray-600 hover:text-black">Video</a>
                    <a href="#" class="text-gray-600 hover:text-black">About</a>
                </nav>
                <button class="px-4 py-2 rounded-xl bg-black text-white">Upload</button>
            </div>
        </header>
    )
}

export default Header;