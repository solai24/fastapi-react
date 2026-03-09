import { useNavigate } from "react-router-dom";
import ProfileDropdown from "./ProfileDropDown";

function Header() {
    const navigate = useNavigate(); // ✅ SAFE HERE

    const handleSuccess = () => {
        navigate("/");  // ✅ redirect works
    };
    return (
        <header className="bg-white shadow-sm sticky top-0 z-50">
            <div className="max-w-7xl mx-auto px-6 py-4 flex justify-between items-center">
                <a href="/"><h1 className="text-2xl font-bold">🎙️ MediaBlog</h1></a>
                <nav className="space-x-6 hidden md:block">
                    <a href="/" className="text-gray-600 hover:text-black">Home</a>
                    <a href="/audios" className="text-gray-600 hover:text-black">Audio</a>
                    <a href="/videos" className="text-gray-600 hover:text-black">Video</a>
                    <a href="/about" className="text-gray-600 hover:text-black">About</a>
                </nav>
                <ProfileDropdown />

                {/* <el-dropdown className="relative ml-3">
                    <button className="relative flex max-w-xs items-center rounded-full focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-indigo-500">
                        <span className="absolute -inset-1.5"></span>
                        <span className="sr-only">Open user menu</span>
                        <img src="https://images.unsplash.com/photo-1472099645785-5658abf4ff4e?ixlib=rb-1.2.1&ixid=eyJhcHBfaWQiOjEyMDd9&auto=format&fit=facearea&facepad=2&w=256&h=256&q=80" alt="" className="size-8 rounded-full outline -outline-offset-1 outline-white/10" />
                    </button>

                    <el-menu anchor="bottom end" popover="auto"
                        className="w-48 origin-top-right rounded-md bg-gray-800 py-1 outline-1 -outline-offset-1 outline-white/10 transition transition-discrete [--anchor-gap:--spacing(2)] data-closed:scale-95 data-closed:transform data-closed:opacity-0 data-enter:duration-100 data-enter:ease-out data-leave:duration-75 data-leave:ease-in">
                        <a href="#" className="block px-4 py-2 text-sm text-gray-300 focus:bg-white/5 focus:outline-hidden">Your profile</a>
                        <a href="#" className="block px-4 py-2 text-sm text-gray-300 focus:bg-white/5 focus:outline-hidden">Settings</a>
                        <a href="#" className="block px-4 py-2 text-sm text-gray-300 focus:bg-white/5 focus:outline-hidden">Sign out</a>
                    </el-menu>
                </el-dropdown> */}
            </div>
        </header>
    )
}

export default Header;