import { useState } from "react"
import Onboarding from "./pages/Onboarding"
import Dashboard from "./pages/Dashboard"

export default function App() {
  const [profile, setProfile] = useState(null)
  return (
    <div>
      {!profile
        ? <Onboarding onComplete={setProfile} />
        : <Dashboard profile={profile} />
      }
    </div>
  )
}
