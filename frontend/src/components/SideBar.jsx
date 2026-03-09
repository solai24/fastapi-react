import { useNavigate } from "react-router-dom";
import FileUploadModal from "./FileUploadModal";

function SideBar() {
    const navigate = useNavigate(); // ✅ SAFE HERE

    const handleSuccess = () => {
        navigate("/");  // ✅ redirect works
    };
    return (
        <aside className="md:col-span-1 bg-white rounded-2xl shadow p-5 space-y-4">
            <h2 className="font-semibold text-lg">Categories</h2>
            <ul className="space-y-2 text-gray-600">
                <li className="hover:text-black cursor-pointer">
                    <a href="/audios">🎧 Audio Blogs</a></li>
                <li className="hover:text-black cursor-pointer">
                    <a href="/videos">🎥 Video Blogs</a></li>
                <li className="hover:text-black cursor-pointer">🔥 Trending</li>
                <li className="hover:text-black cursor-pointer">🕒 Latest</li>
                <li className="hover:text-black cursor-pointer">
                    <FileUploadModal
                        onClose={() => setOpen(false)}
                        onSuccess={handleSuccess}
                    />
                </li>
            </ul>
        </aside>
    )
}

export default SideBar;