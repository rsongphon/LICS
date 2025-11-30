import {
    Button,
    Input,
    Text,
    Box,
    Tabs,
    VStack,
    HStack,
} from "@chakra-ui/react";
import {
    DialogRoot,
    DialogContent,
    DialogHeader,
    DialogTitle,
    DialogBody,
    DialogFooter,
    DialogActionTrigger,
    DialogCloseTrigger,
} from "../../components/ui/dialog";
import { Checkbox } from "../../components/ui/checkbox";
import { useBuilderStore } from "../../stores/builderStore";
import { useEffect, useState } from "react";

interface RoutinePropertiesModalProps {
    isOpen: boolean;
    onClose: () => void;
    routineName: string;
}

const RoutinePropertiesModal = ({ isOpen, onClose, routineName }: RoutinePropertiesModalProps) => {
    const { experiment, updateParam } = useBuilderStore();
    const [localParams, setLocalParams] = useState<Record<string, any>>({});

    // Find the RoutineSettings component for this routine
    // It usually has the same name as the routine or is of type 'RoutineSettings'
    const routine = experiment?.routines[routineName];
    // In PsychoPy, the RoutineSettings component often has the same name as the routine
    const settingsComponent = routine?.components.find(c => c.type === 'RoutineSettings' || c.name === routineName);

    useEffect(() => {
        if (settingsComponent) {
            const params: Record<string, any> = {};
            Object.entries(settingsComponent.params).forEach(([key, param]) => {
                params[key] = param.val;
            });
            setLocalParams(params);
        }
    }, [settingsComponent, isOpen]);

    const handleSave = async () => {
        if (!settingsComponent) return;

        // Save all changed params
        for (const [key, value] of Object.entries(localParams)) {
            if (settingsComponent.params[key]?.val !== value) {
                await updateParam(routineName, settingsComponent.name, key, value);
            }
        }
        onClose();
    };

    const handleChange = (key: string, value: any) => {
        setLocalParams(prev => ({ ...prev, [key]: value }));
    };

    if (!settingsComponent) return null;

    return (
        <DialogRoot open={isOpen} onOpenChange={(e) => !e.open && onClose()}>
            <DialogContent maxW="lg">
                <DialogHeader>
                    <DialogTitle>Properties: {routineName}</DialogTitle>
                </DialogHeader>
                <DialogBody>
                    <Tabs.Root defaultValue="basic">
                        <Tabs.List>
                            <Tabs.Trigger value="basic">Basic</Tabs.Trigger>
                            <Tabs.Trigger value="flow">Flow</Tabs.Trigger>
                            <Tabs.Trigger value="window">Window</Tabs.Trigger>
                            <Tabs.Trigger value="data">Data</Tabs.Trigger>
                            <Tabs.Trigger value="testing">Testing</Tabs.Trigger>
                        </Tabs.List>

                        <Box pt={4}>
                            <Tabs.Content value="basic">
                                <VStack align="stretch" gap={4}>
                                    <Box>
                                        <Text fontSize="sm" fontWeight="bold" mb={1}>Name</Text>
                                        <Input
                                            value={localParams['name'] ?? ''}
                                            onChange={(e) => handleChange('name', e.target.value)}
                                            disabled // Usually routine name change is handled differently
                                        />
                                    </Box>
                                    <Box>
                                        <Text fontSize="sm" fontWeight="bold" mb={1}>Description</Text>
                                        <Input
                                            value={localParams['desc'] ?? ''}
                                            onChange={(e) => handleChange('desc', e.target.value)}
                                            as="textarea"
                                            h="100px"
                                        />
                                    </Box>
                                </VStack>
                            </Tabs.Content>

                            <Tabs.Content value="flow">
                                <VStack align="stretch" gap={4}>
                                    <HStack align="end">
                                        <Box flex={1}>
                                            <Text fontSize="sm" fontWeight="bold" mb={1}>Stop Type</Text>
                                            <NativeSelect
                                                value={localParams['stopType'] ?? 'duration (s)'}
                                                onChange={(e) => handleChange('stopType', e.target.value)}
                                                options={['duration (s)', 'frame N', 'condition']}
                                            />
                                        </Box>
                                        <Box flex={2}>
                                            <Text fontSize="sm" fontWeight="bold" mb={1}>Stop Val</Text>
                                            <Input
                                                value={localParams['stopVal'] ?? ''}
                                                onChange={(e) => handleChange('stopVal', e.target.value)}
                                            />
                                        </Box>
                                    </HStack>
                                    <Box>
                                        <Text fontSize="sm" fontWeight="bold" mb={1}>Expected Duration (s)</Text>
                                        <Input
                                            value={localParams['durationEstim'] ?? ''}
                                            onChange={(e) => handleChange('durationEstim', e.target.value)}
                                        />
                                    </Box>
                                    <Box>
                                        <Text fontSize="sm" fontWeight="bold" mb={1}>Skip if</Text>
                                        <Input
                                            value={localParams['skipIf'] ?? ''}
                                            onChange={(e) => handleChange('skipIf', e.target.value)}
                                        />
                                    </Box>
                                    <Box>
                                        <Checkbox
                                            checked={localParams['forceNonSlip'] ?? false}
                                            onCheckedChange={(e) => handleChange('forceNonSlip', e.checked)}
                                        >
                                            Force Non-Slip Timing
                                        </Checkbox>
                                    </Box>
                                </VStack>
                            </Tabs.Content>

                            <Tabs.Content value="window">
                                <VStack align="stretch" gap={4}>
                                    <Box>
                                        <Checkbox
                                            checked={localParams['useWindowParams'] ?? false}
                                            onCheckedChange={(e) => handleChange('useWindowParams', e.checked)}
                                        >
                                            Different window settings?
                                        </Checkbox>
                                    </Box>
                                    {localParams['useWindowParams'] && (
                                        <>
                                            <Box>
                                                <Text fontSize="sm" fontWeight="bold" mb={1}>Color</Text>
                                                <HStack>
                                                    <Input
                                                        type="color"
                                                        w="50px"
                                                        value={localParams['color']?.startsWith('#') ? localParams['color'] : '#000000'}
                                                        onChange={(e) => handleChange('color', e.target.value)}
                                                    />
                                                    <Input
                                                        value={localParams['color'] ?? ''}
                                                        onChange={(e) => handleChange('color', e.target.value)}
                                                    />
                                                </HStack>
                                            </Box>
                                            <Box>
                                                <Text fontSize="sm" fontWeight="bold" mb={1}>Color Space</Text>
                                                <NativeSelect
                                                    value={localParams['colorSpace'] ?? 'rgb'}
                                                    onChange={(e) => handleChange('colorSpace', e.target.value)}
                                                    options={['rgb', 'rgb255', 'hsv', 'hex', 'dkl', 'lms']}
                                                />
                                            </Box>
                                            <Box>
                                                <Text fontSize="sm" fontWeight="bold" mb={1}>Background Image</Text>
                                                <Input
                                                    value={localParams['backgroundImg'] ?? ''}
                                                    onChange={(e) => handleChange('backgroundImg', e.target.value)}
                                                />
                                            </Box>
                                            <Box>
                                                <Text fontSize="sm" fontWeight="bold" mb={1}>Background Fit</Text>
                                                <NativeSelect
                                                    value={localParams['backgroundFit'] ?? 'none'}
                                                    onChange={(e) => handleChange('backgroundFit', e.target.value)}
                                                    options={['none', 'cover', 'contain', 'fill', 'scale-down']}
                                                />
                                            </Box>
                                        </>
                                    )}
                                </VStack>
                            </Tabs.Content>

                            <Tabs.Content value="data">
                                <VStack align="stretch" gap={4}>
                                    <Box>
                                        <Checkbox
                                            checked={localParams['saveStartStop'] ?? true}
                                            onCheckedChange={(e) => handleChange('saveStartStop', e.checked)}
                                        >
                                            Save onset/offset times
                                        </Checkbox>
                                    </Box>
                                </VStack>
                            </Tabs.Content>

                            <Tabs.Content value="testing">
                                <VStack align="stretch" gap={4}>
                                    <Box>
                                        <Checkbox
                                            checked={localParams['disabled'] ?? false}
                                            onCheckedChange={(e) => handleChange('disabled', e.checked)}
                                        >
                                            Disable Routine
                                        </Checkbox>
                                    </Box>
                                </VStack>
                            </Tabs.Content>
                        </Box>
                    </Tabs.Root>
                </DialogBody>
                <DialogFooter>
                    <DialogActionTrigger asChild>
                        <Button variant="outline" onClick={onClose}>Cancel</Button>
                    </DialogActionTrigger>
                    <Button onClick={handleSave} colorPalette="blue">OK</Button>
                </DialogFooter>
                <DialogCloseTrigger />
            </DialogContent>
        </DialogRoot>
    );
};

// Helper for Native Select
const NativeSelect = ({ value, onChange, options }: { value: string, onChange: (e: any) => void, options: string[] }) => (
    <select
        value={value}
        onChange={onChange}
        style={{
            width: '100%',
            padding: '8px',
            borderRadius: '4px',
            border: '1px solid #E2E8F0',
            backgroundColor: 'white',
            fontSize: '14px'
        }}
    >
        {options.map(opt => (
            <option key={opt} value={opt}>{opt}</option>
        ))}
    </select>
);

export default RoutinePropertiesModal;
