import { Box, HStack, Icon, Text, VStack, Badge } from "@chakra-ui/react"
import { useDrag } from "react-dnd"
import {
  FaFont,
  FaImage,
  FaKeyboard,
  FaMicrochip,
  FaHandPointer,
  FaCog,
  FaPlayCircle,
  FaSquare,
  FaCircle,
  FaDrawPolygon,
  FaMusic,
  FaWaveSquare,
  FaMicrophone,
  FaRedo,
  FaLayerGroup,
  FaCodeBranch,
  FaCode,
  FaStop,
} from "react-icons/fa"

const DraggableComponent = ({
  type,
  icon,
  label,
}: {
  type: string
  icon: any
  label: string
}) => {
  const [{ isDragging }, drag] = useDrag(() => ({
    type: "component",
    item: { type },
    collect: (monitor) => ({
      isDragging: monitor.isDragging(),
    }),
  }))

  return (
    <Box
      ref={drag}
      p={3}
      bg="white"
      borderRadius="md"
      boxShadow="sm"
      cursor="grab"
      opacity={isDragging ? 0.5 : 1}
      _hover={{ boxShadow: "md", bg: "gray.50" }}
      w="100%"
    >
      <HStack>
        <Icon as={icon} color="blue.500" />
        <Text fontSize="sm" fontWeight="medium">
          {label}
        </Text>
      </HStack>
    </Box>
  )
}

const ComponentPalette = () => {
  return (
    <Box
      w="250px"
      h="100%"
      bg="gray.100"
      borderRight="1px"
      borderColor="gray.200"
      p={4}
    >
      <Text fontSize="lg" fontWeight="bold" mb={4}>
        Components
      </Text>
      <VStack gap={3} align="stretch">
        {/* NEW: Visual Primitives Section */}
        <HStack justify="space-between">
          <Text
            fontSize="xs"
            color="gray.500"
            fontWeight="bold"
            textTransform="uppercase"
          >
            Visual Primitives
          </Text>
          <Badge colorScheme="green" fontSize="xx-small">
            New
          </Badge>
        </HStack>
        <DraggableComponent type="rect" icon={FaSquare} label="Rectangle" />
        <DraggableComponent type="circle" icon={FaCircle} label="Circle" />
        <DraggableComponent type="polygon" icon={FaDrawPolygon} label="Polygon" />
        <DraggableComponent type="textstim" icon={FaFont} label="Text Stim" />
        <DraggableComponent type="imagestim" icon={FaImage} label="Image Stim" />

        <Text
          fontSize="xs"
          color="gray.500"
          fontWeight="bold"
          textTransform="uppercase"
          mt={4}
        >
          Stimuli
        </Text>
        <DraggableComponent type="text" icon={FaFont} label="Text" />
        <DraggableComponent type="image" icon={FaImage} label="Image" />

        <HStack justify="space-between" mt={4}>
          <Text
            fontSize="xs"
            color="gray.500"
            fontWeight="bold"
            textTransform="uppercase"
          >
            Input Components
          </Text>
          <Badge colorScheme="green" fontSize="xx-small">
            New
          </Badge>
        </HStack>
        <DraggableComponent
          type="keyboard"
          icon={FaKeyboard}
          label="Keyboard"
        />
        <DraggableComponent
          type="mouse"
          icon={FaHandPointer}
          label="Mouse"
        />

        <HStack justify="space-between" mt={4}>
          <Text
            fontSize="xs"
            color="gray.500"
            fontWeight="bold"
            textTransform="uppercase"
          >
            Audio Components
          </Text>
          <Badge colorScheme="green" fontSize="xx-small">
            New
          </Badge>
        </HStack>
        <DraggableComponent type="sound" icon={FaMusic} label="Sound" />
        <DraggableComponent type="tone" icon={FaWaveSquare} label="Tone" />
        <DraggableComponent
          type="microphone"
          icon={FaMicrophone}
          label="Microphone"
        />

        <HStack justify="space-between" mt={4}>
          <Text
            fontSize="xs"
            color="gray.500"
            fontWeight="bold"
            textTransform="uppercase"
          >
            Control Flow
          </Text>
          <Badge colorScheme="green" fontSize="xx-small">
            New
          </Badge>
        </HStack>
        <DraggableComponent type="loop" icon={FaRedo} label="Loop" />
        <DraggableComponent type="routine" icon={FaLayerGroup} label="Routine" />
        <DraggableComponent type="if" icon={FaCodeBranch} label="If Condition" />
        <DraggableComponent type="code" icon={FaCode} label="Code" />
        <DraggableComponent type="break" icon={FaStop} label="Break" />

        <Text
          fontSize="xs"
          color="gray.500"
          fontWeight="bold"
          textTransform="uppercase"
          mt={4}
        >
          Responses
        </Text>

        <Text
          fontSize="xs"
          color="gray.500"
          fontWeight="bold"
          textTransform="uppercase"
          mt={4}
        >
          I/O
        </Text>
        <DraggableComponent
          type="gpio"
          icon={FaMicrochip}
          label="GPIO Output"
        />

        {/* DEPRECATED: Touch Tasks Section */}
        <HStack justify="space-between" mt={4}>
          <Text
            fontSize="xs"
            color="gray.500"
            fontWeight="bold"
            textTransform="uppercase"
          >
            Touch Tasks
          </Text>
          <Badge colorScheme="orange" fontSize="xx-small">
            Deprecated
          </Badge>
        </HStack>
        <DraggableComponent
          type="start_screen"
          icon={FaPlayCircle}
          label="Start Screen"
        />
        <DraggableComponent
          type="touch_target"
          icon={FaHandPointer}
          label="Touch Target"
        />
        <DraggableComponent
          type="touch_task_controller"
          icon={FaCog}
          label="Task Controller"
        />
      </VStack>
    </Box>
  )
}

export default ComponentPalette
