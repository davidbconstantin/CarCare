import {
    BarChart,
    Bar,
    XAxis,
    YAxis,
    CartesianGrid,
    Tooltip,
    ResponsiveContainer
} from 'recharts';

import type { MaintenanceRecord } from '../types';


interface ExpenseChartProps {
    records: MaintenanceRecord[];
}

export default function ExpenseChart({
    records
}: ExpenseChartProps) {

    // Calculate expenses for each month
    const monthlyExpenses: Record<string, number> = {};

    for (const record of records) {

        const month = record.service_date.slice(0, 7);

        if (!monthlyExpenses[month]) {
            monthlyExpenses[month] = 0;
        }

        monthlyExpenses[month] += record.cost;
    }

    // Prepare data for the chart
    const chartData = Object.keys(monthlyExpenses)
        .sort()
        .map(month => ({
            month: month,
            expenses: Number(
                monthlyExpenses[month].toFixed(2)
            )
        }));

    return (
        <div className="dashboard-panel">

            <h3>Monthly Expenses</h3>

            {chartData.length === 0 ? (
                <p>No maintenance expenses recorded yet.</p>
            ) : (
                <ResponsiveContainer width="100%" height={280}>

                    <BarChart data={chartData}>
                        <CartesianGrid strokeDasharray="3 3" />
                        <XAxis dataKey="month" />
                        <YAxis />
                        <Tooltip />

                        <Bar
                            dataKey="expenses"
                            name="Expenses (€)"
                            fill="#2563eb"
                            radius={[5, 5, 0, 0]}
                        />

                    </BarChart>

                </ResponsiveContainer>
            )}

        </div>
    );
}