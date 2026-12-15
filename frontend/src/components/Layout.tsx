import type { ReactNode } from 'react';
import Sidebar from './Sidebar';

interface LayoutProps {
    currentPage: string;
    setCurrentPage: (page: string) => void;
    logout: () => void;
    email: string;
    children: ReactNode;
}

export default function Layout({
    currentPage,
    setCurrentPage,
    logout,
    email,
    children
}: LayoutProps) {

    return (
        <div className="app-layout">

            <Sidebar
                currentPage={currentPage}
                setCurrentPage={setCurrentPage}
                logout={logout}
            />

            <div className="main-content">

                <header className="topbar">
                    <h2>{currentPage}</h2>

                    <div className="user-details">
                        <span>{email}</span>
                    </div>
                </header>

                <main className="page-content">
                    {children}
                </main>

            </div>

        </div>
    );
}