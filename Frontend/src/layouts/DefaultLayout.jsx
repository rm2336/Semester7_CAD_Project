import Header from '../partials/Header';
import Footer from '../partials/Footer';

export default function DefaultLayout({ children }) {
    return (
        <div className="d-flex flex-column min-vh-100">
            <Header />
            <main className="flex-grow-1 py-4">
                <div className="container">
                    {children}
                </div>
            </main>
            <Footer />
        </div>
    );
}