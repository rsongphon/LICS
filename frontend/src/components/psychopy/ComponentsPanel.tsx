import { Box, Button, VStack, Text } from "@chakra-ui/react";
import { useBuilderStore } from "../../stores/builderStore";

const COMPONENTS = [
    { type: 'Text', label: 'Text' },
    { type: 'Image', label: 'Image' },
    { type: 'Keyboard', label: 'Keyboard' },
    { type: 'Mouse', label: 'Mouse' },
    { type: 'Sound', label: 'Sound' },
    { type: 'Code', label: 'Code' },
];

const ComponentsPanel = () => {
    const { activeRoutine, addComponent } = useBuilderStore();

    const handleAddComponent = (type: string) => {
        if (!activeRoutine) return;
        // Generate a unique name (simple logic for now, backend might handle collision or throw error)
        const name = `${type.toLowerCase()}_${Date.now().toString().slice(-4)}`;
        addComponent(activeRoutine, type, name);
    };

    return (
        <Box p={4}>
            <Text fontWeight="bold" mb={4}>Components</Text>
            <VStack align="stretch" gap={2}>
                {COMPONENTS.map((comp) => (
                    <Button
                        key={comp.type}
                        size="sm"
                        onClick={() => handleAddComponent(comp.type)}
                        disabled={!activeRoutine}
                        colorScheme="blue"
                        variant="outline"
                        justifyContent="flex-start"
                    >
                        {comp.label}
                    </Button>
                ))}
            </VStack>
        </Box>
    );
};

export default ComponentsPanel;
