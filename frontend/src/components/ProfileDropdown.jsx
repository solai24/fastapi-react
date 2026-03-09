import { useState, useRef, useEffect } from "react";

export default function ProfileDropdown() {
    const [open, setOpen] = useState(false);
    const dropdownRef = useRef(null);

    // Close on outside click
    useEffect(() => {
        const handleClickOutside = (e) => {
            if (dropdownRef.current && !dropdownRef.current.contains(e.target)) {
                setOpen(false);
            }
        };
        document.addEventListener("mousedown", handleClickOutside);
        return () =>
            document.removeEventListener("mousedown", handleClickOutside);
    }, []);

    return (
        <div className="relative ml-3" ref={dropdownRef}>
            {/* Avatar Button */}
            <button
                onClick={() => setOpen((prev) => !prev)}
                className="flex items-center rounded-full focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-indigo-500"
            >
                <span className="sr-only">Open user menu</span>
                <img
                    src="https://images.unsplash.com/photo-1472099645785-5658abf4ff4e?auto=format&fit=facearea&facepad=2&w=256&h=256&q=80"
                    alt="Profile"
                    className="size-8 rounded-full outline -outline-offset-1 outline-white/10"
                />
            </button>

            {/* Dropdown Menu */}
            <div
                className={`absolute right-0 mt-2 w-48 origin-top-right rounded-md bg-gray-600 text-blue-600 py-1 shadow-lg outline outline-1 -outline-offset-1 outline-white/10 transition-all duration-150
        ${open ? "scale-100 opacity-100" : "scale-95 opacity-0 pointer-events-none"}`}
            >
                <a
                    href="/profile"
                    className="block px-4 py-2 text-sm text-gray-300 hover:bg-white/5"
                >
                    Your Profile
                </a>
                <a
                    href="/settings"
                    className="block px-4 py-2 text-sm text-gray-300 hover:bg-white/5"
                >
                    Settings
                </a>
                <hr className="my-1 border-white/10" />
                <button
                    onClick={() => console.log("logout")}
                    className="block w-full text-left px-4 py-2 text-sm text-gray-300 hover:bg-white/5"
                >
                    Sign out
                </button>
            </div>
        </div>
    );
}
