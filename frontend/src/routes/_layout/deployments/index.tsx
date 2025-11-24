import {
    Badge,
    Box,
    Container,
    Heading,
    Table,
    Text,
    Spinner,
    Flex,
} from "@chakra-ui/react"
import { useQuery } from "@tanstack/react-query"
import { createFileRoute } from "@tanstack/react-router"

export const Route = createFileRoute("/_layout/deployments/")({
    component: DeploymentsPage,
})

function DeploymentsPage() {
    const { data: deployments, isLoading, error } = useQuery({
        queryKey: ["deployments"],
        queryFn: async () => {
            const token = localStorage.getItem("access_token")
            const response = await fetch("/api/v1/deployments/", {
                headers: {
                    "Authorization": `Bearer ${token}`
                }
            })
            if (!response.ok) {
                throw new Error("Failed to fetch deployments")
            }
            return response.json()
        },
    })

    if (isLoading) {
        return (
            <Flex justify="center" align="center" h="100vh">
                <Spinner size="xl" />
            </Flex>
        )
    }

    if (error) {
        return (
            <Container maxW="full">
                <Text color="red.500">Error loading deployments: {error.message}</Text>
            </Container>
        )
    }

    return (
        <Container maxW="full">
            <Heading size="lg" mb={8} pt={8}>
                Deployments
            </Heading>
            <Box overflowX="auto">
                <Table.Root variant="outline">
                    <Table.Header>
                        <Table.Row>
                            <Table.ColumnHeader>ID</Table.ColumnHeader>
                            <Table.ColumnHeader>Experiment ID</Table.ColumnHeader>
                            <Table.ColumnHeader>Device ID</Table.ColumnHeader>
                            <Table.ColumnHeader>Status</Table.ColumnHeader>
                            <Table.ColumnHeader>Deployed At</Table.ColumnHeader>
                            <Table.ColumnHeader>Started At</Table.ColumnHeader>
                            <Table.ColumnHeader>Completed At</Table.ColumnHeader>
                        </Table.Row>
                    </Table.Header>
                    <Table.Body>
                        {deployments?.map((deployment: any) => (
                            <Table.Row key={deployment.id}>
                                <Table.Cell>{deployment.id.substring(0, 8)}...</Table.Cell>
                                <Table.Cell>{deployment.experiment_id}</Table.Cell>
                                <Table.Cell>{deployment.device_id}</Table.Cell>
                                <Table.Cell>
                                    <Badge
                                        colorScheme={
                                            deployment.status === "running"
                                                ? "blue"
                                                : deployment.status === "completed"
                                                    ? "green"
                                                    : deployment.status === "failed"
                                                        ? "red"
                                                        : "gray"
                                        }
                                    >
                                        {deployment.status}
                                    </Badge>
                                </Table.Cell>
                                <Table.Cell>
                                    {new Date(deployment.deployed_at).toLocaleString()}
                                </Table.Cell>
                                <Table.Cell>
                                    {deployment.started_at
                                        ? new Date(deployment.started_at).toLocaleString()
                                        : "-"}
                                </Table.Cell>
                                <Table.Cell>
                                    {deployment.completed_at
                                        ? new Date(deployment.completed_at).toLocaleString()
                                        : "-"}
                                </Table.Cell>
                            </Table.Row>
                        ))}
                    </Table.Body>
                </Table.Root>
            </Box>
        </Container>
    )
}
