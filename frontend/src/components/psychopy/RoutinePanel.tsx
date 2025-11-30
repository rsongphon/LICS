import React, { useState } from 'react';
import { Box, Text, IconButton, Flex } from '@chakra-ui/react';
import { useBuilderStore } from '../../stores/builderStore';
import { TimelineView } from './TimelineView';
import RoutinePropertiesModal from './RoutinePropertiesModal';
import { LuSettings } from "react-icons/lu";

export const RoutinePanel: React.FC = () => {
    const { experiment, activeRoutine } = useBuilderStore();
    const [isPropertiesOpen, setIsPropertiesOpen] = useState(false);

    if (!activeRoutine) {
        return (
            <Box h="100%" display="flex" alignItems="center" justifyContent="center" bg="gray.50">
                <Text color="gray.500">Select a routine to view its components</Text>
            </Box>
        );
    }

    const routine = experiment?.routines[activeRoutine];

    if (!routine) {
        return (
            <Box h="100%" display="flex" alignItems="center" justifyContent="center" bg="gray.50">
                <Text color="gray.500">Routine not found</Text>
            </Box>
        );
    }

    // Filter out RoutineSettings component from the timeline view
    // In PsychoPy, the Routine Settings component has the same name as the Routine
    const visibleComponents = routine.components.filter(c => c.type !== 'RoutineSettings' && c.name !== routine.name);

    return (
        <Box h="100%" bg="white" display="flex" flexDirection="column">
            <Box p={2} borderBottom="1px solid" borderColor="gray.200" bg="gray.100">
                <Flex justify="space-between" align="center">
                    <Flex align="center" gap={2}>
                        <Text fontWeight="bold" fontSize="sm">{routine.name}</Text>
                        <IconButton
                            aria-label="Routine settings"
                            variant="ghost"
                            size="xs"
                            onClick={() => setIsPropertiesOpen(true)}
                        >
                            <LuSettings />
                        </IconButton>
                    </Flex>
                </Flex>
            </Box>
            <Box flex={1} overflow="hidden">
                <TimelineView routineName={routine.name} components={visibleComponents} />
            </Box>

            <RoutinePropertiesModal
                isOpen={isPropertiesOpen}
                onClose={() => setIsPropertiesOpen(false)}
                routineName={routine.name}
            />
        </Box>
    );
};
