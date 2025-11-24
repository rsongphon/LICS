import {
    Button,
    VStack,
    Text,
    Badge,
    HStack,
    Spinner,
} from "@chakra-ui/react"
import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query"
import { useState } from "react"
import { FaRocket } from "react-icons/fa"

import { DevicesService } from "../../client"
import { toaster } from "../ui/toaster"
import {
    DialogRoot,
    DialogTrigger,
    DialogContent,
    DialogHeader,
    DialogTitle,
    DialogBody,
    DialogFooter,
    DialogCloseTrigger,
} from "../ui/dialog"
import { Radio, RadioGroup } from "../ui/radio"

interface DeployModalProps {
    experimentId: string
    experimentName: string
}

export default function DeployModal({ experimentId, experimentName }: DeployModalProps) {
    const [isOpen, setIsOpen] = useState(false)
    const [selectedDeviceId, setSelectedDeviceId] = useState<string | null>(null)
    const queryClient = useQueryClient()

    const { data: devices, isLoading: isLoadingDevices } = useQuery({
        queryKey: ["devices"],
        queryFn: () => DevicesService.readDevices({}),
    })

    // Filter for online devices
    const onlineDevices = devices?.data.filter((d: any) => d.status === "online") || []

    const deployMutation = useMutation({
        mutationFn: async (deviceId: string) => {
            // Manually fetch since client might not be updated
            const token = localStorage.getItem("access_token")
            const response = await fetch(`/api/v1/experiments/${experimentId}/deploy`, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                    "Authorization": `Bearer ${token}`
                },
                body: JSON.stringify({ device_id: deviceId })
            })
            if (!response.ok) {
                const error = await response.json()
                throw new Error(error.detail || "Deployment failed")
            }
            return response.json()
        },
        onSuccess: () => {
            toaster.create({
                title: "Deployment started",
                type: "success",
                duration: 3000,
            })
            setIsOpen(false)
            queryClient.invalidateQueries({ queryKey: ["deployments"] })
        },
        onError: (error: any) => {
            toaster.create({
                title: "Deployment failed",
                description: error.message,
                type: "error",
                duration: 3000,
            })
        },
    })

    const handleDeploy = () => {
        if (selectedDeviceId) {
            deployMutation.mutate(selectedDeviceId)
        }
    }

    return (
        <DialogRoot open={isOpen} onOpenChange={(e) => setIsOpen(e.open)}>
            <DialogTrigger asChild>
                <Button colorScheme="purple">
                    <FaRocket style={{ marginRight: "8px" }} /> Deploy
                </Button>
            </DialogTrigger>
            <DialogContent>
                <DialogHeader>
                    <DialogTitle>Deploy Experiment: {experimentName}</DialogTitle>
                </DialogHeader>
                <DialogBody>
                    {isLoadingDevices ? (
                        <Spinner />
                    ) : onlineDevices.length === 0 ? (
                        <Text>No online devices found. Please connect a device.</Text>
                    ) : (
                        <RadioGroup
                            value={selectedDeviceId || ""}
                            onValueChange={(e) => setSelectedDeviceId(e.value)}
                        >
                            <VStack align="start" gap={4}>
                                {onlineDevices.map((device: any) => (
                                    <Radio key={device.id} value={device.id}>
                                        <HStack>
                                            <Text>{device.name}</Text>
                                            <Badge colorScheme="green">Online</Badge>
                                        </HStack>
                                    </Radio>
                                ))}
                            </VStack>
                        </RadioGroup>
                    )}
                </DialogBody>
                <DialogFooter>
                    <Button variant="outline" onClick={() => setIsOpen(false)}>
                        Cancel
                    </Button>
                    <Button
                        colorScheme="purple"
                        onClick={handleDeploy}
                        loading={deployMutation.isPending}
                        disabled={!selectedDeviceId}
                    >
                        Deploy
                    </Button>
                </DialogFooter>
                <DialogCloseTrigger />
            </DialogContent>
        </DialogRoot>
    )
}
