import { Input, VStack, NativeSelect, HStack } from "@chakra-ui/react"
import { useEffect, useRef } from "react"
import { useForm } from "react-hook-form"
import type { Node } from "reactflow"
import { useBuilderStore } from "../../../stores/BuilderStore"
import { Field } from "../../ui/field"
import { Checkbox } from "../../ui/checkbox"
import { ImageComponentParams } from "../types"

export const ImagePropertiesForm = ({ node }: { node: Node }) => {
    const { setNodeProps } = useBuilderStore()

    const defaultValues: ImageComponentParams = {
        name: node.data.name || "image",
        startType: node.data.startType || "time (s)",
        startVal: node.data.startVal || 0.0,
        stopType: node.data.stopType || "duration (s)",
        stopVal: node.data.stopVal || 1.0,
        startEstim: node.data.startEstim || "",
        durationEstim: node.data.durationEstim || "",
        saveStartStop: node.data.saveStartStop !== undefined ? node.data.saveStartStop : true,
        syncScreenRefresh: node.data.syncScreenRefresh !== undefined ? node.data.syncScreenRefresh : true,
        disabled: node.data.disabled || false,

        units: node.data.units || "from exp settings",
        color: node.data.color || "white",
        colorSpace: node.data.colorSpace || "rgb",
        pos: node.data.pos || [0, 0],
        ori: node.data.ori || 0,
        opacity: node.data.opacity,
        contrast: node.data.contrast || 1,

        image: node.data.image || "",
        mask: node.data.mask,
        textureResolution: node.data.textureResolution || 128,
        interpolate: node.data.interpolate || "linear",
        flipVert: node.data.flipVert || false,
        flipHoriz: node.data.flipHoriz || false,
        anchor: node.data.anchor || "center",
    }

    const { register, watch, setValue, getValues } = useForm<ImageComponentParams>({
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
                name: node.data.name || "image",
                startType: node.data.startType || "time (s)",
                startVal: node.data.startVal || 0.0,
                stopType: node.data.stopType || "duration (s)",
                stopVal: node.data.stopVal || 1.0,
                startEstim: node.data.startEstim || "",
                durationEstim: node.data.durationEstim || "",
                saveStartStop: node.data.saveStartStop !== undefined ? node.data.saveStartStop : true,
                syncScreenRefresh: node.data.syncScreenRefresh !== undefined ? node.data.syncScreenRefresh : true,
                disabled: node.data.disabled || false,

                units: node.data.units || "from exp settings",
                color: node.data.color || "white",
                colorSpace: node.data.colorSpace || "rgb",
                pos: node.data.pos || [0, 0],
                ori: node.data.ori || 0,
                opacity: node.data.opacity,
                contrast: node.data.contrast || 1,

                image: node.data.image || "",
                mask: node.data.mask,
                textureResolution: node.data.textureResolution || 128,
                interpolate: node.data.interpolate || "linear",
                flipVert: node.data.flipVert || false,
                flipHoriz: node.data.flipHoriz || false,
                anchor: node.data.anchor || "center",
            }

            Object.entries(newDefaults).forEach(([key, value]) => {
                setValue(key as any, value)
            })

            previousNodeIdRef.current = node.id
            isInitialMountRef.current = true
        }
    }, [node.id, node.data, setValue])

    useEffect(() => {
        if (previousNodeIdRef.current === node.id) {
            const currentPos = getValues("pos")
            const currentX = currentPos?.[0]
            const currentY = currentPos?.[1]
            if (node.position.x !== currentX || node.position.y !== currentY) {
                setValue("pos", [node.position.x, node.position.y])
            }
        }
    }, [node.position.x, node.position.y, node.id, setValue, getValues])

    return (
        <VStack gap={4} align="stretch">
            <Field label="Name">
                <Input {...register("name")} />
            </Field>

            <Field label="Image File">
                <Input {...register("image")} />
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

            <HStack>
                <Field label="Position X">
                    <Input
                        type="number"
                        step={0.01}
                        value={watch("pos")[0]}
                        onChange={(e) => {
                            const val = parseFloat(e.target.value);
                            setValue("pos", [isNaN(val) ? 0 : val, watch("pos")[1]]);
                        }}
                    />
                </Field>
                <Field label="Position Y">
                    <Input
                        type="number"
                        step={0.01}
                        value={watch("pos")[1]}
                        onChange={(e) => {
                            const val = parseFloat(e.target.value);
                            setValue("pos", [watch("pos")[0], isNaN(val) ? 0 : val]);
                        }}
                    />
                </Field>
            </HStack>

            <Field label="Size (w, h)">
                {/* Placeholder for size input, assuming it might be added to BaseVisualComponentParams later or handled differently */}
                <Input placeholder="0.5, 0.5" />
            </Field>

            <Field label="Orientation">
                <Input type="number" {...register("ori", { valueAsNumber: true })} />
            </Field>

            <HStack>
                <Checkbox {...register("flipHoriz")}>Flip Horiz</Checkbox>
                <Checkbox {...register("flipVert")}>Flip Vert</Checkbox>
            </HStack>
        </VStack>
    )
}
