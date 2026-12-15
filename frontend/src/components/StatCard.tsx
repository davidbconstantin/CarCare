import type { ReactNode } from 'react';

interface StatCardProps {
    title: string;
    value: string | number;
    icon: ReactNode;
}

export default function StatCard({
    title,
    value,
    icon
}: StatCardProps) {

    return (
        <div className="stat-card">

            <div className="stat-icon">
                {icon}
            </div>

            <p>{title}</p>

            <h2>{value}</h2>

        </div>
    );
}