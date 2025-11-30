import { Box, Flex, Text, VStack, Button } from "@chakra-ui/react";
import { useBuilderStore } from "../../stores/builderStore";
import { InsertRoutineMenu } from "./InsertRoutineMenu";
import { useState } from "react";

const FlowPanel = () => {
    const { experiment, activeRoutine, setActiveRoutine, addRoutine, insertRoutineToFlow } = useBuilderStore();
    const [hoveredIndex, setHoveredIndex] = useState<number | null>(null);

    if (!experiment) return null;

    const handleInsertRoutine = async (index: number, routineName: string, isNew: boolean) => {
        if (isNew) {
            await addRoutine(routineName);
        }
        await insertRoutineToFlow(routineName, index);
    };

    return (
        <Flex h="100%" overflow="hidden">
            {/* Left Sidebar */}
            <Box w="150px" bg="gray.50" borderRight="1px solid" borderColor="gray.200" p={2} flexShrink={0}>
                <VStack align="stretch" gap={2}>
                    <InsertRoutineMenu onInsert={(name, isNew) => handleInsertRoutine(experiment.flow.length, name, isNew)} />
                    <Button
                        size="xs"
                        variant="solid"
                        colorPalette="gray"
                        h="100%"
                        borderRadius="md"
                        px={2}
                        fontSize="xs"
                        disabled
                    >
                        Insert Loop
                    </Button>
                </VStack>
            </Box>

            {/* Flow Visualization */}
            <Flex p={4} gap={0} overflowX="auto" alignItems="center" flex={1}>
                <Text fontWeight="bold" mr={4} flexShrink={0}>Flow:</Text>

                {/* Start Line */}
                <Box w="20px" h="2px" bg="gray.300" />

                {experiment.flow.map((item, index) => (
                    <Flex key={`${item.name}-${index}`} alignItems="center">
                        {/* Inline Insert Trigger */}
                        <Box
                            position="relative"
                            w="20px"
                            h="20px"
                            display="flex"
                            alignItems="center"
                            justifyContent="center"
                            onMouseEnter={() => setHoveredIndex(index)}
                            onMouseLeave={() => setHoveredIndex(null)}
                        >
                            <Box w="100%" h="2px" bg="gray.300" position="absolute" />
                            {hoveredIndex === index && (
                                <Box position="absolute" zIndex={1}>
                                    <InsertRoutineMenu onInsert={(name, isNew) => handleInsertRoutine(index, name, isNew)} />
                                </Box>
                            )}
                        </Box>

                        <Box
                            p={2}
                            bg={item.type === 'Routine' ? (activeRoutine === item.name ? "green.100" : "green.400") : "gray.100"}
                            border="1px solid"
                            borderColor={activeRoutine === item.name ? "green.500" : "green.600"}
                            borderRadius="md"
                            cursor={item.type === 'Routine' ? "pointer" : "default"}
                            onClick={() => {
                                if (item.type === 'Routine') setActiveRoutine(item.name);
                            }}
                            minW="100px"
                            textAlign="center"
                            color={item.type === 'Routine' ? "white" : "black"}
                            _hover={{ bg: item.type === 'Routine' ? "green.300" : "gray.200" }}
                        >
                            <Text fontSize="lg" fontWeight="bold">{item.name}</Text>
                            <Text fontSize="xs" opacity={0.8}>{item.type}</Text>
                        </Box>

                        {/* Connector Line after item */}
                        <Box w="20px" h="2px" bg="gray.300" />
                    </Flex>
                ))}

                {/* Final Insert Trigger */}
                <Box
                    position="relative"
                    w="20px"
                    h="20px"
                    display="flex"
                    alignItems="center"
                    justifyContent="center"
                    onMouseEnter={() => setHoveredIndex(experiment.flow.length)}
                    onMouseLeave={() => setHoveredIndex(null)}
                >
                    <Box w="100%" h="2px" bg="gray.300" position="absolute" />
                    {hoveredIndex === experiment.flow.length && (
                        <Box position="absolute" zIndex={1}>
                            <InsertRoutineMenu onInsert={(name, isNew) => handleInsertRoutine(experiment.flow.length, name, isNew)} />
                        </Box>
                    )}
                </Box>
                <Box w="20px" h="2px" bg="gray.300" />
            </Flex>
        </Flex>
    );
};

export default FlowPanel;
