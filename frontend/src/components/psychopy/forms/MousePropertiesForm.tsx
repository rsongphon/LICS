import { Input, VStack, NativeSelect, HStack } from "@chakra-ui/react"
import { useEffect, useRef } from "react"
import { useForm } from "react-hook-form"
import type { Node } from "reactflow"
import { useBuilderStore } from "../../../stores/BuilderStore"
import { Field } from "../../ui/field"
import { Checkbox } from "../../ui/checkbox"
import { MouseComponentParams } from "../types"

export const MousePropertiesForm = ({ node }: { node: Node }) => {
    const { setNodeProps } = useBuilderStore()

    const defaultValues: MouseComponentParams = {
        name: node.data.name || "mouse",
        startType: node.data.startType || "time (s)",
        startVal: node.data.startVal || 0.0,
        stopType: node.data.stopType || "duration (s)",
        stopVal: node.data.stopVal || 1.0,
        startEstim: node.data.startEstim || "",
        durationEstim: node.data.durationEstim || "",
        saveStartStop: node.data.saveStartStop !== undefined ? node.data.saveStartStop : true,
        syncScreenRefresh: node.data.syncScreenRefresh !== undefined ? node.data.syncScreenRefresh : true,
        disabled: node.data.disabled || false,

        saveMouseState: node.data.saveMouseState || "on click",
        forceEndRoutineOnPress: node.data.forceEndRoutineOnPress || "never",
        timeRelativeTo: node.data.timeRelativeTo || "mouse onset",
        newClicksOnly: node.data.newClicksOnly !== undefined ? node.data.newClicksOnly : true,
        clickable: node.data.clickable || [],
        saveParamsClickable: node.data.saveParamsClickable || [],
        storeCorrect: node.data.storeCorrect || false,
        correctAns: node.data.correctAns || "",
    }

    const { register, watch, setValue } = useForm<MouseComponentParams>({
        defaultValues,
    })

    const previousNodeIdRef = useRef(node.id)
    const isInitialMountRef = useRef(true)
    const values = watch()

    useEffect(() => {
        if (isInitialMountRef.current) {
            isInitialMountRef.current = false
            return
        }

        if (previousNodeIdRef.current === node.id) {
            setNodeProps(node.id, values)
        }
    }, [node.id, setNodeProps, values])

    useEffect(() => {
        if (previousNodeIdRef.current !== node.id) {
            const newDefaults = {
                name: node.data.name || "mouse",
                startType: node.data.startType || "time (s)",
                startVal: node.data.startVal || 0.0,
                stopType: node.data.stopType || "duration (s)",
                stopVal: node.data.stopVal || 1.0,
                startEstim: node.data.startEstim || "",
                durationEstim: node.data.durationEstim || "",
                saveStartStop: node.data.saveStartStop !== undefined ? node.data.saveStartStop : true,
                syncScreenRefresh: node.data.syncScreenRefresh !== undefined ? node.data.syncScreenRefresh : true,
                disabled: node.data.disabled || false,

                saveMouseState: node.data.saveMouseState || "on click",
                forceEndRoutineOnPress: node.data.forceEndRoutineOnPress || "never",
                timeRelativeTo: node.data.timeRelativeTo || "mouse onset",
                newClicksOnly: node.data.newClicksOnly !== undefined ? node.data.newClicksOnly : true,
                clickable: node.data.clickable || [],
                saveParamsClickable: node.data.saveParamsClickable || [],
                storeCorrect: node.data.storeCorrect || false,
                correctAns: node.data.correctAns || "",
            }

            Object.entries(newDefaults).forEach(([key, value]) => {
                setValue(key as any, value)
            })

            previousNodeIdRef.current = node.id
            isInitialMountRef.current = true
        }
    }, [node.id, node.data, setValue])

    return (
        <VStack gap={4} align="stretch">
            <Field label="Name">
                <Input {...register("name")} />
            </Field>

            <HStack>
                <Field label="Start Type">
                    <NativeSelect.Root>
                        <NativeSelect.Field {...register("startType")}>
                            <option value="time (s)">time (s)</option>
                            <option value="frame N">frame N</option>
                            <option value="condition">condition</option>
                        </NativeSelect.Field>
                    </NativeSelect.Root>
                </Field>
                <Field label="Start Value">
                    <Input {...register("startVal")} />
                </Field>
            </HStack>

            <HStack>
                <Field label="Stop Type">
                    <NativeSelect.Root>
                        <NativeSelect.Field {...register("stopType")}>
                            <option value="duration (s)">duration (s)</option>
                            <option value="duration (frames)">duration (frames)</option>
                            <option value="time (s)">time (s)</option>
                            <option value="frame N">frame N</option>
                            <option value="condition">condition</option>
                        </NativeSelect.Field>
                    </NativeSelect.Root>
                </Field>
                <Field label="Stop Value">
                    <Input {...register("stopVal")} />
                </Field>
            </HStack>

            <Field label="Save Mouse State">
                <NativeSelect.Root>
                    <NativeSelect.Field {...register("saveMouseState")}>
                        <option value="final">final</option>
                        <option value="on click">on click</option>
                        <option value="on valid click">on valid click</option>
                        <option value="every frame">every frame</option>
                        <option value="never">never</option>
                    </NativeSelect.Field>
                </NativeSelect.Root>
            </Field>

            <Field label="End Routine On Press">
                <NativeSelect.Root>
                    <NativeSelect.Field {...register("forceEndRoutineOnPress")}>
                        <option value="never">never</option>
                        <option value="any click">any click</option>
                        <option value="valid click">valid click</option>
                        <option value="correct click">correct click</option>
                    </NativeSelect.Field>
                </NativeSelect.Root>
            </Field>

            <Field label="Time Relative To">
                <NativeSelect.Root>
                    <NativeSelect.Field {...register("timeRelativeTo")}>
                        <option value="mouse onset">mouse onset</option>
                        <option value="experiment">experiment</option>
                        <option value="routine">routine</option>
                    </NativeSelect.Field>
                </NativeSelect.Root>
            </Field>

            <Field label="Clickable Stimuli (comma separated)">
                <Input placeholder="target, foil" />
                {/* TODO: Bind to clickable array */}
            </Field>

            <Checkbox {...register("newClicksOnly")}>New Clicks Only</Checkbox>
            <Checkbox {...register("storeCorrect")}>Store Correct</Checkbox>

            {watch("storeCorrect") && (
                <Field label="Correct Answer">
                    <Input {...register("correctAns")} />
                </Field>
            )}
        </VStack>
    )
}
