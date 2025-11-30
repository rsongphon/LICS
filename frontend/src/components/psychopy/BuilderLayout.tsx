import { Box, Grid, GridItem, Button, Text, Flex } from "@chakra-ui/react";
import { useEffect, useState } from "react";
import * as builderService from "../../api/builderService";
import { useBuilderStore } from "../../stores/builderStore";
import FlowPanel from "./FlowPanel";
import { RoutinePanel } from "./RoutinePanel";
import ComponentsPanel from "./ComponentsPanel";
import PropertiesDialog from "./PropertiesDialog";
import CodePreview from "./CodePreview";

const BuilderLayout = () => {
    const { fetchExperiment, experiment } = useBuilderStore();

    useEffect(() => {
        fetchExperiment();
    }, [fetchExperiment]);

    const [compiledCode, setCompiledCode] = useState<string>("");
    const [viewMode, setViewMode] = useState<'builder' | 'code'>('builder');
    const [isLoading, setIsLoading] = useState(false);
    const [compileTarget, setCompileTarget] = useState<'PsychoPy' | 'PsychoJS'>('PsychoPy');

    const handleCompile = async () => {
        setIsLoading(true);
        try {
            const result = await builderService.compileExperiment(compileTarget);
            setCompiledCode(result.code);
            setViewMode('code');
        } catch (error) {
            console.error("Compilation failed:", error);
            alert("Compilation failed. See console for details.");
        } finally {
            setIsLoading(false);
        }
    };

    if (!experiment) {
        return <Box>Loading...</Box>;
    }

    return (
        <Box h="100vh" display="flex" flexDirection="column">
            {/* Toolbar */}
            <Box bg="gray.800" p={2} display="flex" alignItems="center" gap={4}>
                <Text color="white" fontWeight="bold" mr={4}>PsychoPy Builder (Web)</Text>

                {viewMode === 'builder' ? (
                    <Flex gap={2}>
                        <select
                            value={compileTarget}
                            onChange={(e) => setCompileTarget(e.target.value as 'PsychoPy' | 'PsychoJS')}
                            style={{ padding: '4px', borderRadius: '4px' }}
                        >
                            <option value="PsychoPy">Python</option>
                            <option value="PsychoJS">PsychoJS (JS)</option>
                        </select>
                        <Button size="sm" colorPalette="green" onClick={handleCompile} loading={isLoading}>
                            Compile to {compileTarget === 'PsychoPy' ? 'Python' : 'JS'}
                        </Button>
                        {compileTarget === 'PsychoJS' && (
                            <Button
                                size="sm"
                                colorPalette="blue"
                                onClick={async () => {
                                    try {
                                        setIsLoading(true);
                                        // First compile to ensure latest code
                                        await builderService.compileExperiment('PsychoJS');
                                        // Then run locally
                                        const result = await builderService.runLocalExperiment();
                                        // Open in new tab
                                        // Construct full URL if it's relative
                                        const url = result.url.startsWith('http') ? result.url : `${import.meta.env.VITE_API_URL || 'http://localhost:8000'}${result.url}`;
                                        window.open(url, '_blank');
                                    } catch (error) {
                                        console.error("Failed to launch experiment:", error);
                                        alert("Failed to launch experiment. See console for details.");
                                    } finally {
                                        setIsLoading(false);
                                    }
                                }}
                                loading={isLoading}
                            >
                                Launch Local
                            </Button>
                        )}
                    </Flex>
                ) : (
                    <Button size="sm" variant="outline" colorPalette="gray" bg="white" onClick={() => setViewMode('builder')}>Back to Builder</Button>
                )}
            </Box>

            {viewMode === 'builder' ? (
                <Grid
                    templateAreas={`"routine components"
                              "flow flow"`}
                    gridTemplateRows={'1fr 200px'}
                    gridTemplateColumns={'1fr 250px'}
                    flex={1}
                    gap="1"
                    color="blackAlpha.700"
                    fontWeight="bold"
                >
                    <GridItem area={'routine'} bg="white" border="1px solid #e2e8f0" overflow="auto">
                        <RoutinePanel />
                    </GridItem>
                    <GridItem area={'components'} bg="gray.50" border="1px solid #e2e8f0" overflow="auto">
                        <ComponentsPanel />
                    </GridItem>
                    <GridItem area={'flow'} bg="white" border="1px solid #e2e8f0" overflow="auto">
                        <FlowPanel />
                    </GridItem>
                    <PropertiesDialog />
                </Grid>
            ) : (
                <Box flex={1} overflow="hidden">
                    <CodePreview
                        code={compiledCode}
                        isLoading={isLoading}
                        language={compileTarget === 'PsychoPy' ? 'python' : 'javascript'}
                    />
                </Box>
            )}
        </Box>
    );
};

export default BuilderLayout;
