import { useState, type FormEvent } from 'react';
import { loginUser, registerUser, setToken } from './api';
import Garage from './Garage';
import './App.css';
import Layout from './components/Layout';

// Pages
import Dashboard from './pages/Dashboard';
import Expenses from './pages/Expenses';
import ServiceAlerts from './pages/ServiceAlerts';

export default function App() {

    const [loggedIn, setLoggedIn] = useState(false);
    const [registering, setRegistering] = useState(false);

    const [email, setEmail] = useState('');
    const [password, setPassword] = useState('');

    const [error, setError] = useState('');
    const [message, setMessage] = useState('');
    const [busy, setBusy] = useState(false);

    const [currentPage, setCurrentPage] = useState('Dashboard');

    // Handle login and registration
    async function handleSubmit(event: FormEvent) {

        event.preventDefault();

        setError('');
        setMessage('');
        setBusy(true);

        try {

            if (registering) {

                await registerUser({ email, password });

                setRegistering(false);
                setPassword('');
                setMessage('Account created. You can now log in.');

            } else {

                const result = await loginUser({ email, password });

                setToken(result.access_token);
                setPassword('');
                setLoggedIn(true);
            }

        } catch {

            if (registering) {
                setError('Registration failed. Check your details.');
            } else {
                setError('Login failed. Check your details and connection.');
            }

        } finally {
            setBusy(false);
        }
    }

    // Log the user out
    function logout() {

        setToken('');
        setLoggedIn(false);
        setEmail('');
        setPassword('');
        setError('');
        setMessage('');
    }

        
  if (loggedIn) {
    return (
        <Layout
            currentPage={currentPage}
            setCurrentPage={setCurrentPage}
            logout={logout}
            email={email}
        >

            {currentPage === 'Dashboard' ? (

                <Dashboard />

            ) : currentPage === 'My Garage' ? (

                <Garage key="vehicles" page="vehicles" />

            ) : currentPage === 'Maintenance' ? (

                <Garage key="maintenance" page="maintenance" />

            ) : currentPage === 'Expenses' ? (

                <Expenses />

            ) : currentPage === 'Service Alerts' ? (

                <ServiceAlerts />

            ) : null}

        </Layout>
    );
}
    // Display login and registration
    return (

        <div className="auth-page">

            <div className="auth-card">

                <h1>CarCare</h1>

                <p>Manage your vehicle maintenance</p>

                <h2>
                    {registering ? 'Create Account' : 'Login'}
                </h2>

                {error && (
                    <p className="auth-error" role="alert">{error}</p>
                )}

                {message && (
                    <p className="auth-success" role="status">{message}</p>
                )}

                <form onSubmit={handleSubmit}>

                    <label htmlFor="email">Email</label>

                    <input
                        id="email"
                        type="email"
                        autoComplete="email"
                        value={email}
                        onChange={event => setEmail(event.target.value)}
                        required
                    />

                    <label htmlFor="password">Password</label>

                    <input
                        id="password"
                        type="password"
                        autoComplete={registering ? 'new-password' : 'current-password'}
                        value={password}
                        onChange={event => setPassword(event.target.value)}
                        minLength={registering ? 12 : 1}
                        maxLength={128}
                        required
                    />

                    {registering && (
                        <small>
                            Password must contain at least 12 characters.
                        </small>
                    )}

                    <button type="submit" disabled={busy}>
                        {busy
                            ? 'Please wait...'
                            : registering
                                ? 'Register'
                                : 'Login'}
                    </button>

                </form>

                <button
                    className="auth-switch"
                    disabled={busy}
                    onClick={() => {
                        setRegistering(!registering);
                        setError('');
                        setMessage('');
                        setPassword('');
                    }}
                >
                    {registering
                        ? 'Already have an account? Login'
                        : 'Create a new account'}
                </button>

            </div>

        </div>
    );
}