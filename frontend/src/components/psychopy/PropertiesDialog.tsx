import {
    Button,
    VStack,
    Input,
    Text,
    Box,
    Flex,
} from "@chakra-ui/react";
import {
    DialogRoot,
    DialogContent,
    DialogHeader,
    DialogTitle,
    DialogBody,
    DialogFooter,
    DialogActionTrigger,
} from "../../components/ui/dialog";
import { useBuilderStore } from "../../stores/builderStore";
import { useEffect, useState } from "react";

const PropertiesDialog = () => {
    const { experiment, activeComponent, setActiveComponent, updateParam } = useBuilderStore();
    const [localParams, setLocalParams] = useState<Record<string, any>>({});

    const isOpen = !!activeComponent;

    const componentData = activeComponent && experiment?.routines[activeComponent.routine]?.components.find(c => c.name === activeComponent.name);

    useEffect(() => {
        if (componentData) {
            const params: Record<string, any> = {};
            Object.entries(componentData.params).forEach(([key, param]) => {
                params[key] = param.val;
            });
            setLocalParams(params);
        }
    }, [componentData]);

    const handleClose = () => {
        setActiveComponent(null, null);
    };

    const handleSave = async () => {
        console.log("handleSave called");
        if (!activeComponent || !componentData) {
            console.log("No active component or data");
            return;
        }
        // Save all changed params
        for (const [key, value] of Object.entries(localParams)) {
            if (componentData.params[key].val !== value) {
                console.log(`Updating param ${key} to ${value}`);
                await updateParam(activeComponent.routine, activeComponent.name, key, value);
            }
        }
        handleClose();
    };

    if (!componentData) return null;

    return (
        <DialogRoot open={isOpen} onOpenChange={(e) => !e.open && handleClose()}>
            <DialogContent>
                <DialogHeader>
                    <DialogTitle>Properties: {componentData.name}</DialogTitle>
                </DialogHeader>
                <DialogBody>
                    <VStack align="stretch" gap={4} maxH="60vh" overflowY="auto">
                        {Object.entries(componentData.params).map(([key]) => (
                            <Box key={key}>
                                <Text fontSize="sm" fontWeight="bold" mb={1}>{key}</Text>
                                <Flex gap={2}>
                                    <Input
                                        value={localParams[key] ?? ''}
                                        onChange={(e) => setLocalParams({ ...localParams, [key]: e.target.value })}
                                    />
                                </Flex>
                            </Box>
                        ))}
                    </VStack>
                </DialogBody>
                <DialogFooter>
                    <DialogActionTrigger asChild>
                        <Button variant="outline" onClick={handleClose}>Cancel</Button>
                    </DialogActionTrigger>
                    <Button onClick={handleSave} colorPalette="blue">Save</Button>
                </DialogFooter>
            </DialogContent>
        </DialogRoot>
    );
};

export default PropertiesDialog;
