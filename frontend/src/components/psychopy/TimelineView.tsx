import React, { useMemo } from 'react';
import { Box, Flex, Text } from '@chakra-ui/react';
import { ComponentJSON as PsychoPyComponent } from '../../types/psychopy';
import { useBuilderStore } from '../../stores/builderStore';

interface TimelineViewProps {
    routineName: string;
    components: PsychoPyComponent[];
}

const SCALE = 100; // pixels per second
const HEADER_HEIGHT = 30;
const ROW_HEIGHT = 40;
const LEFT_PANEL_WIDTH = 150;

const getComponentTiming = (component: PsychoPyComponent) => {
    const params = component.params;
    let start = 0;
    let duration = 1; // Default duration if unknown

    // Parse start
    if (params['startType']?.val === 'time (s)' && params['startVal']) {
        const val = parseFloat(params['startVal'].val as string);
        if (!isNaN(val)) start = val;
    }

    // Parse duration/stop
    if (params['stopType']?.val === 'duration (s)' && params['stopVal']) {
        const val = parseFloat(params['stopVal'].val as string);
        if (!isNaN(val)) duration = val;
    } else if (params['stopType']?.val === 'time (s)' && params['stopVal']) {
        const val = parseFloat(params['stopVal'].val as string);
        if (!isNaN(val)) duration = val - start;
    }

    return { start, duration };
};

export const TimelineView: React.FC<TimelineViewProps> = ({ routineName, components }) => {
    const { activeComponent, setActiveComponent } = useBuilderStore();

    // Calculate max time for grid
    const maxTime = useMemo(() => {
        let max = 2; // Minimum 2 seconds
        components.forEach(c => {
            const { start, duration } = getComponentTiming(c);
            if (start + duration > max) max = start + duration;
        });
        return max + 1; // Add some padding
    }, [components]);

    return (
        <Box w="100%" h="100%" overflow="hidden" display="flex" flexDirection="column">
            {/* Time Axis Header */}
            <Flex h={`${HEADER_HEIGHT}px`} borderBottom="1px solid" borderColor="gray.300" bg="gray.50">
                <Box w={`${LEFT_PANEL_WIDTH}px`} flexShrink={0} borderRight="1px solid" borderColor="gray.300" p={1}>
                    <Text fontSize="xs" fontWeight="bold" color="gray.500">Component</Text>
                </Box>
                <Box flex={1} position="relative" overflow="hidden">
                    {Array.from({ length: Math.ceil(maxTime) + 1 }).map((_, i) => (
                        <Box key={i} position="absolute" left={`${i * SCALE}px`} top={0} bottom={0} borderLeft="1px solid" borderColor="gray.200">
                            <Text fontSize="xs" color="gray.500" ml={1}>{i}s</Text>
                        </Box>
                    ))}
                </Box>
            </Flex>

            {/* Component Rows */}
            <Box flex={1} overflowY="auto">
                {components.map((component) => {
                    const { start, duration } = getComponentTiming(component);
                    const isActive = activeComponent?.name === component.name;

                    return (
                        <Flex
                            key={component.name}
                            h={`${ROW_HEIGHT}px`}
                            borderBottom="1px solid"
                            borderColor="gray.100"
                            bg={isActive ? "blue.50" : "white"}
                            onClick={() => setActiveComponent(routineName, component.name)}
                            cursor="pointer"
                            _hover={{ bg: isActive ? "blue.50" : "gray.50" }}
                        >
                            {/* Component Name/Icon */}
                            <Flex
                                w={`${LEFT_PANEL_WIDTH}px`}
                                flexShrink={0}
                                borderRight="1px solid"
                                borderColor="gray.300"
                                align="center"
                                px={2}
                            >
                                <Text fontSize="sm" overflow="hidden" textOverflow="ellipsis" whiteSpace="nowrap">{component.name}</Text>
                            </Flex>

                            {/* Timeline Bar */}
                            <Box flex={1} position="relative">
                                {/* Grid lines background */}
                                {Array.from({ length: Math.ceil(maxTime) + 1 }).map((_, i) => (
                                    <Box key={i} position="absolute" left={`${i * SCALE}px`} top={0} bottom={0} borderLeft="1px dashed" borderColor="gray.100" />
                                ))}

                                {/* The Bar */}
                                <Box
                                    position="absolute"
                                    left={`${start * SCALE}px`}
                                    top="8px"
                                    height={`${ROW_HEIGHT - 16}px`}
                                    width={`${duration * SCALE}px`}
                                    bg={isActive ? "blue.400" : "blue.200"}
                                    borderRadius="md"
                                    boxShadow="sm"
                                    border="1px solid"
                                    borderColor={isActive ? "blue.600" : "blue.300"}
                                />
                            </Box>
                        </Flex>
                    );
                })}
            </Box>
        </Box>
    );
};
