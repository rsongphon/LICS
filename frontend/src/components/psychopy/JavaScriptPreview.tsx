import { Box, Button, Center, HStack, Spinner, Text, VStack } from "@chakra-ui/react"
import type React from "react"
import { useEffect, useRef, useState } from "react"
import { FaCode, FaDownload, FaPlay, FaStop } from "react-icons/fa"

interface JavaScriptPreviewProps {
  experimentId: string
  htmlCode: string | null
  isLoading?: boolean
}

const JavaScriptPreview: React.FC<JavaScriptPreviewProps> = ({
  experimentId,
  htmlCode,
  isLoading = false,
}) => {
  const iframeRef = useRef<HTMLIFrameElement>(null)
  const [isRunning, setIsRunning] = useState(false)
  const [showCode, setShowCode] = useState(false)

  useEffect(() => {
    // Reset running state when code changes
    setIsRunning(false)
  }, [htmlCode])

  const handleRunPreview = () => {
    if (!htmlCode || !iframeRef.current) return

    // Write HTML content to iframe
    const iframeDoc = iframeRef.current.contentDocument
    if (iframeDoc) {
      iframeDoc.open()
      iframeDoc.write(htmlCode)
      iframeDoc.close()
      setIsRunning(true)
    }
  }

  const handleStopPreview = () => {
    if (!iframeRef.current) return

    // Reload iframe to stop experiment
    const iframeDoc = iframeRef.current.contentDocument
    if (iframeDoc) {
      iframeDoc.open()
      iframeDoc.write("<html><body><p>Preview stopped</p></body></html>")
      iframeDoc.close()
      setIsRunning(false)
    }
  }

  const handleExport = async () => {
    try {
      const response = await fetch(
        `/api/experiments/${experimentId}/export?target=javascript`,
        {
          method: "GET",
          headers: {
            Authorization: `Bearer ${localStorage.getItem("access_token")}`,
          },
        }
      )

      if (!response.ok) {
        throw new Error("Export failed")
      }

      // Get filename from Content-Disposition header
      const contentDisposition = response.headers.get("Content-Disposition")
      const filenameMatch = contentDisposition?.match(/filename="?(.+)"?/)
      const filename = filenameMatch ? filenameMatch[1] : "experiment_javascript.zip"

      // Download the file
      const blob = await response.blob()
      const url = window.URL.createObjectURL(blob)
      const a = document.createElement("a")
      a.href = url
      a.download = filename
      document.body.appendChild(a)
      a.click()
      window.URL.revokeObjectURL(url)
      document.body.removeChild(a)
    } catch (error) {
      console.error("Export failed:", error)
      alert("Failed to export experiment. Please try again.")
    }
  }

  if (isLoading) {
    return (
      <Center h="100%" w="100%">
        <Spinner size="xl" color="blue.500" />
      </Center>
    )
  }

  if (!htmlCode) {
    return (
      <Center h="100%" w="100%" bg="gray.50">
        <VStack gap={4}>
          <Text color="gray.500" fontSize="lg">
            No JavaScript code generated yet
          </Text>
          <Text color="gray.400" fontSize="sm">
            Click "Compile to JavaScript" to generate web preview
          </Text>
        </VStack>
      </Center>
    )
  }

  return (
    <Box h="100%" w="100%" position="relative" display="flex" flexDirection="column">
      {/* Toolbar */}
      <HStack
        p={3}
        bg="white"
        borderBottom="1px"
        borderColor="gray.200"
        justify="space-between"
      >
        <HStack gap={2}>
          <Button
            size="sm"
            colorScheme={isRunning ? "red" : "green"}
            onClick={isRunning ? handleStopPreview : handleRunPreview}
          >
            {isRunning ? (
              <>
                <FaStop style={{ marginRight: "8px" }} /> Stop
              </>
            ) : (
              <>
                <FaPlay style={{ marginRight: "8px" }} /> Run Preview
              </>
            )}
          </Button>
          <Button
            size="sm"
            variant="outline"
            onClick={() => setShowCode(!showCode)}
          >
            <FaCode style={{ marginRight: "8px" }} />
            {showCode ? "Hide" : "Show"} HTML Source
          </Button>
          <Button
            size="sm"
            colorScheme="blue"
            onClick={handleExport}
            disabled={!htmlCode}
          >
            <FaDownload style={{ marginRight: "8px" }} />
            Export ZIP
          </Button>
        </HStack>
        <Text fontSize="sm" color="gray.600">
          Experiment ID: {experimentId}
        </Text>
      </HStack>

      {/* Preview or Code */}
      {showCode ? (
        <Box
          flex="1"
          overflow="auto"
          bg="gray.50"
          p={4}
          fontFamily="mono"
          fontSize="sm"
        >
          <pre style={{ whiteSpace: "pre-wrap", wordBreak: "break-word" }}>
            {htmlCode}
          </pre>
        </Box>
      ) : (
        <Box flex="1" bg="white" position="relative">
          <iframe
            ref={iframeRef}
            title="PsychoJS Preview"
            style={{
              width: "100%",
              height: "100%",
              border: "none",
              backgroundColor: "#808080",
            }}
          />
          {!isRunning && (
            <Center
              position="absolute"
              top="0"
              left="0"
              right="0"
              bottom="0"
              bg="blackAlpha.600"
              pointerEvents="none"
            >
              <VStack gap={3}>
                <Text color="white" fontSize="xl" fontWeight="bold">
                  Preview Ready
                </Text>
                <Text color="whiteAlpha.800">
                  Click "Run Preview" to start the experiment
                </Text>
              </VStack>
            </Center>
          )}
        </Box>
      )}
    </Box>
  )
}

export default JavaScriptPreview
