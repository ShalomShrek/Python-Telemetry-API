import { useEffect, useState } from 'react'
import { api } from './api'


function App() {
    const [telemetry, setTelemetry] = useState([])
    const [alerts, setAlerts] = useState([])


    useEffect(() => {
        api.get('/telemetry').then(r => setTelemetry(r.data))
        console.log(telemetry.id)
        api.get('/alerts').then(r => setAlerts(r.data))
    }, [])


    return (
        <div style={{ padding: 20 }}>
            <h1>Telemetry Dashboard</h1>


            <h2>Alerts</h2>
            {alerts.map(a => (
                <div key={a.id} style={{ color: 'red' }}>{a.message}</div>
            ))}


            <h2>Telemetry</h2>
            <table border="1" cellPadding="5">
                <thead>
                    <tr>
                        <th>Source</th>
                        <th>Result</th>
                        <th>Timestamp</th>
                        <th>Schedule</th>
                    </tr>
                </thead>
                <tbody>
                    {telemetry.map(t => (
                        <tr key={t.id}>
                            <td>{t.source}</td>
                            <td>{t.result ? 'Successful' : 'Unsuccessful'}</td>
                            <td>{t.ts}</td>
                            <td>{t.schedule}</td>
                        </tr>
                    ))}
                </tbody>
            </table>
        </div>
    )
}
export default App;
