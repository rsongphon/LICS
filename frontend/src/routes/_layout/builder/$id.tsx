import { createFileRoute } from "@tanstack/react-router"
import BuilderLayout from "../../../components/psychopy/BuilderLayout"

export const Route = createFileRoute("/_layout/builder/$id")({
  component: BuilderPage,
})

function BuilderPage() {
  // In the future, we will use the ID to load a specific experiment from the backend.
  // For now, the backend manages a singleton experiment instance.
  // const { id } = Route.useParams()

  return (
    <div style={{ height: 'calc(100vh - 60px)' }}>
      <BuilderLayout />
    </div>
  )
}
