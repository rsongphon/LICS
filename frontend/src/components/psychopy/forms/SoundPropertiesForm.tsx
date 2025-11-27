import { Input, VStack, NativeSelect, HStack } from "@chakra-ui/react"
import { useEffect, useRef } from "react"
import { useForm } from "react-hook-form"
import type { Node } from "reactflow"
import { useBuilderStore } from "../../../stores/BuilderStore"
import { Field } from "../../ui/field"
import { Checkbox } from "../../ui/checkbox"
import { SoundComponentParams } from "../types"

export const SoundPropertiesForm = ({ node }: { node: Node }) => {
    const { setNodeProps } = useBuilderStore()

    const defaultValues: SoundComponentParams = {
        name: node.data.name || "sound_1",
        startType: node.data.startType || "time (s)",
        startVal: node.data.startVal || 0.0,
        stopType: node.data.stopType || "duration (s)",
        stopVal: node.data.stopVal || 1.0,
        startEstim: node.data.startEstim || "",
        durationEstim: node.data.durationEstim || "",
        saveStartStop: node.data.saveStartStop !== undefined ? node.data.saveStartStop : true,
        syncScreenRefresh: node.data.syncScreenRefresh !== undefined ? node.data.syncScreenRefresh : true,
        disabled: node.data.disabled || false,

        sound: node.data.sound || "A",
        volume: node.data.volume || 1,
        hamming: node.data.hamming !== undefined ? node.data.hamming : true,
        stopWithRoutine: node.data.stopWithRoutine !== undefined ? node.data.stopWithRoutine : true,
        forceEndRoutine: node.data.forceEndRoutine || false,
    }

    const { register, watch, setValue } = useForm<SoundComponentParams>({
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
                name: node.data.name || "sound_1",
                startType: node.data.startType || "time (s)",
                startVal: node.data.startVal || 0.0,
                stopType: node.data.stopType || "duration (s)",
                stopVal: node.data.stopVal || 1.0,
                startEstim: node.data.startEstim || "",
                durationEstim: node.data.durationEstim || "",
                saveStartStop: node.data.saveStartStop !== undefined ? node.data.saveStartStop : true,
                syncScreenRefresh: node.data.syncScreenRefresh !== undefined ? node.data.syncScreenRefresh : true,
                disabled: node.data.disabled || false,

                sound: node.data.sound || "A",
                volume: node.data.volume || 1,
                hamming: node.data.hamming !== undefined ? node.data.hamming : true,
                stopWithRoutine: node.data.stopWithRoutine !== undefined ? node.data.stopWithRoutine : true,
                forceEndRoutine: node.data.forceEndRoutine || false,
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

            <Field label="Sound">
                <Input {...register("sound")} placeholder="A, 440, or filename" />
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

            <Field label="Volume">
                <Input type="number" step={0.1} {...register("volume", { valueAsNumber: true })} />
            </Field>

            <Checkbox {...register("hamming")}>Hamming Window</Checkbox>
            <Checkbox {...register("stopWithRoutine")}>Stop With Routine</Checkbox>
            <Checkbox {...register("forceEndRoutine")}>Force End Routine</Checkbox>
        </VStack>
    )
}
