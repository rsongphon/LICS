import { Box, Text, VStack, Badge } from "@chakra-ui/react"
import { useEffect, useState, useCallback } from "react"
import { useBuilderStore } from "../../stores/BuilderStore"
import { FormBuilder } from "./FormBuilder"
import { componentRegistry } from "./componentDefinitions"

// Import legacy forms for deprecated touch task components
import { StartScreenPropertiesForm } from "./forms/StartScreenPropertiesForm"
import { TouchTargetPropertiesForm } from "./forms/TouchTargetPropertiesForm"
import { TouchTaskControllerPropertiesForm } from "./forms/TouchTaskControllerPropertiesForm"

// Separate component wrapper to prevent hook ordering issues
const PrimitiveFormWrapper = ({
  componentType,
  initialValues,
  onChange
}: {
  componentType: string;
  initialValues: Record<string, unknown>;
  onChange: (values: Record<string, unknown>) => void
}) => {
  return (
    <FormBuilder
      componentType={componentType}
      initialValues={initialValues}
      onChange={onChange}
    />
  )
}

const PropertiesPanel = () => {
  const { selectedNode, nodes, setNodeProps } = useBuilderStore()
  const [registryInitialized, setRegistryInitialized] = useState(false)

  // Initialize component registry on mount
  useEffect(() => {
    componentRegistry.initialize().then(() => {
      setRegistryInitialized(true)
    })
  }, [])

  // Get the current node data from the nodes array to ensure we have fresh data
  const currentNode = selectedNode
    ? nodes.find(n => n.id === selectedNode.id) || selectedNode
    : null

  // Handle property changes from FormBuilder
  // IMPORTANT: Memoize this function to prevent FormBuilder re-renders
  const handlePropertyChange = useCallback((values: Record<string, unknown>) => {
    if (!currentNode) return
    setNodeProps(currentNode.id, {
      ...currentNode.data,
      properties: values,
    })
  }, [currentNode?.id, setNodeProps]) // Only depend on id and setNodeProps, not the entire data object

  if (!currentNode) {
    return (
      <Box
        w="300px"
        h="100%"
        bg="gray.100"
        borderLeft="1px"
        borderColor="gray.200"
        p={4}
      >
        <Text color="gray.500" textAlign="center" mt={10}>
          Select a component to edit properties
        </Text>
      </Box>
    )
  }

  if (!registryInitialized) {
    return (
      <Box
        w="300px"
        h="100%"
        bg="white"
        borderLeft="1px"
        borderColor="gray.200"
        p={4}
      >
        <Text color="gray.500" textAlign="center" mt={10}>
          Loading component definitions...
        </Text>
      </Box>
    )
  }

  // Check if this is a PsychoPy primitive component
  const isPrimitive = componentRegistry.hasComponent(currentNode.data.type)

  // Check if this is a deprecated touch task component
  const isDeprecated = [
    "start_screen",
    "touch_target",
    "touch_task_controller"
  ].includes(currentNode.data.type)

  return (
    <Box
      w="300px"
      h="100%"
      bg="white"
      borderLeft="1px"
      borderColor="gray.200"
      p={4}
      overflowY="auto"
    >
      <Text fontSize="lg" fontWeight="bold" mb={4}>
        Properties
      </Text>
      <VStack align="stretch" gap={4}>
        <Box>
          <Text fontWeight="medium">Type: {currentNode.data.type}</Text>
          <Text fontSize="sm" color="gray.500">
            ID: {currentNode.id}
          </Text>

          {/* Show badge for deprecated components */}
          {isDeprecated && (
            <Badge colorScheme="orange" mt={2}>
              Deprecated - Touch Task Component
            </Badge>
          )}

          {/* Show badge for new primitive components */}
          {isPrimitive && (
            <Badge colorScheme="green" mt={2}>
              PsychoPy Primitive
            </Badge>
          )}
        </Box>

        {/* NEW: Use FormBuilder for PsychoPy primitive components */}
        {isPrimitive && (
          <PrimitiveFormWrapper
            componentType={currentNode.data.type}
            initialValues={currentNode.data.properties}
            onChange={handlePropertyChange}
          />
        )}

        {/* LEGACY: Keep old forms for deprecated touch task components */}
        {isDeprecated && currentNode.data.type === "start_screen" && (
          <StartScreenPropertiesForm node={currentNode} />
        )}

        {isDeprecated && currentNode.data.type === "touch_target" && (
          <TouchTargetPropertiesForm node={currentNode} />
        )}

        {isDeprecated && currentNode.data.type === "touch_task_controller" && (
          <TouchTaskControllerPropertiesForm node={currentNode} />
        )}

        {/* Show message for unknown component types */}
        {!isPrimitive && !isDeprecated && (
          <Text color="orange.500" fontSize="sm">
            Unknown component type: {currentNode.data.type}
            <br />
            Please use PsychoPy primitive components.
          </Text>
        )}
      </VStack>
    </Box>
  )
}

export default PropertiesPanel
