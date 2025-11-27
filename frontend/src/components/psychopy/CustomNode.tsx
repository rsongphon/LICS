import { memo } from 'react'
import { Handle, Position, type NodeProps } from 'reactflow'
import { Box, Text } from '@chakra-ui/react'

const CustomNode = ({ data, selected }: NodeProps) => {
    return (
        <Box
            px={4}
            py={2}
            borderRadius="md"
            bg={selected ? 'blue.50' : 'white'}
            border="2px solid"
            borderColor={selected ? 'blue.500' : 'gray.300'}
            minW="120px"
            boxShadow="sm"
            _hover={{ boxShadow: 'md' }}
        >
            <Text fontSize="sm" fontWeight="medium" textAlign="center">
                {data.label || data.type || 'Component'}
            </Text>

            {/* Connection handles for flow */}
            <Handle type="target" position={Position.Top} />
            <Handle type="source" position={Position.Bottom} />
        </Box>
    )
}

export default memo(CustomNode)
