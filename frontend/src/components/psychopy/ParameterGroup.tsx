/**
 * ParameterGroup - Collapsible parameter section
 *
 * Implements progressive disclosure pattern:
 * - Basic: Always expanded
 * - Timing: Always expanded
 * - Appearance: Collapsed by default
 * - Advanced: Collapsed by default
 */

import { useState } from 'react';
import { Box, Heading, VStack, IconButton } from '@chakra-ui/react';
import { LuChevronDown, LuChevronRight } from 'react-icons/lu';
import type { ParameterGroup as ParameterGroupType } from './componentDefinitions';

interface ParameterGroupProps {
  group: ParameterGroupType;
  children: React.ReactNode;
  defaultExpanded?: boolean;
}

// Group metadata for display
const GROUP_CONFIG: Record<
  ParameterGroupType,
  { label: string; defaultExpanded: boolean; description: string }
> = {
  basic: {
    label: 'Basic Properties',
    defaultExpanded: true,
    description: 'Essential properties for this component',
  },
  appearance: {
    label: 'Appearance',
    defaultExpanded: false,
    description: 'Visual styling and presentation',
  },
  timing: {
    label: 'Timing',
    defaultExpanded: true,
    description: 'When and for how long this component appears',
  },
  advanced: {
    label: 'Advanced',
    defaultExpanded: false,
    description: 'Advanced options and fine-tuning',
  },
};

export function ParameterGroup({
  group,
  children,
  defaultExpanded,
}: ParameterGroupProps) {
  const config = GROUP_CONFIG[group];
  const [isExpanded, setIsExpanded] = useState(
    defaultExpanded ?? config.defaultExpanded
  );

  return (
    <Box
      borderWidth="1px"
      borderRadius="md"
      p={4}
      mb={4}
      bg={isExpanded ? 'white' : 'gray.50'}
    >
      {/* Header with expand/collapse button */}
      <Box
        display="flex"
        alignItems="center"
        justifyContent="space-between"
        mb={isExpanded ? 3 : 0}
        cursor="pointer"
        onClick={() => setIsExpanded(!isExpanded)}
      >
        <Box>
          <Heading size="sm" mb={1}>
            {config.label}
          </Heading>
          {!isExpanded && (
            <Box fontSize="xs" color="gray.600">
              {config.description}
            </Box>
          )}
        </Box>

        <IconButton
          aria-label={isExpanded ? 'Collapse' : 'Expand'}
          size="sm"
          variant="ghost"
          onClick={(e: React.MouseEvent<HTMLButtonElement>) => {
            e.stopPropagation();
            setIsExpanded(!isExpanded);
          }}
        >
          {isExpanded ? <LuChevronDown /> : <LuChevronRight />}
        </IconButton>
      </Box>

      {/* Collapsible content */}
      {isExpanded && (
        <VStack gap={3} align="stretch">
          {children}
        </VStack>
      )}
    </Box>
  );
}
