import {
    LayoutDashboard,
    Car,
    Wrench,
    Wallet,
    Bell,
    LogOut
} from 'lucide-react';

interface SidebarProps {
    currentPage: string;
    setCurrentPage: (page: string) => void;
    logout: () => void;
}

export default function Sidebar({
    currentPage,
    setCurrentPage,
    logout
}: SidebarProps) {

    // Pages available in the navigation
    const pages = [
        { name: 'Dashboard', icon: LayoutDashboard },
        { name: 'My Garage', icon: Car },
        { name: 'Maintenance', icon: Wrench },
        { name: 'Expenses', icon: Wallet },
        { name: 'Service Alerts', icon: Bell }
    ];

    return (
        <aside className="sidebar">

            <div className="sidebar-logo">
                <Car size={30} />
                <h2>CarCare</h2>
            </div>

            <p className="sidebar-label">MANAGEMENT</p>

            <nav className="sidebar-navigation">

                {pages.map((page) => {
                    const Icon = page.icon;

                    return (
                        <button
                            key={page.name}
                            className={
                                currentPage === page.name
                                    ? 'nav-item active'
                                    : 'nav-item'
                            }
                            onClick={() => setCurrentPage(page.name)}
                        >
                            <Icon size={20} />
                            <span>{page.name}</span>
                        </button>
                    );
                })}

            </nav>

            <div className="sidebar-bottom">
                <button
                    className="nav-item"
                    onClick={logout}
                >
                    <LogOut size={20} />
                    <span>Logout</span>
                </button>

                <small>CarCare V0.4</small>
            </div>

        </aside>
    );
}