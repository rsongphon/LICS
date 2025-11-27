import { Input, VStack } from "@chakra-ui/react"
import { useEffect, useRef } from "react"
import { useForm } from "react-hook-form"
import type { Node } from "reactflow"
import { useBuilderStore } from "../../../stores/BuilderStore"
import { Field } from "../../ui/field"

interface StartScreenProperties {
  image_path: string
  background_color: string
}

export const StartScreenPropertiesForm = ({ node }: { node: Node }) => {
  const { setNodeProps } = useBuilderStore()
  const { register, watch, setValue } = useForm<StartScreenProperties>({
    defaultValues: {
      image_path: node.data.image_path || "",
      background_color: node.data.background_color || "black",
    },
  })

  const previousNodeIdRef = useRef(node.id)
  const isInitialMountRef = useRef(true)

  const image_path = watch("image_path")
  const background_color = watch("background_color")

  useEffect(() => {
    if (isInitialMountRef.current) {
      isInitialMountRef.current = false
      return
    }

    if (previousNodeIdRef.current === node.id) {
      setNodeProps(node.id, { image_path, background_color })
    }
  }, [node.id, setNodeProps, image_path, background_color])

  useEffect(() => {
    if (previousNodeIdRef.current !== node.id) {
      setValue("image_path", node.data.image_path || "")
      setValue("background_color", node.data.background_color || "black")
      previousNodeIdRef.current = node.id
      isInitialMountRef.current = true
    }
  }, [node.id, node.data.image_path, node.data.background_color, setValue])

  return (
    <VStack gap={4} align="stretch">
      <Field
        label="Image Path"
        helperText="Path to start image (e.g., /images/banana.png)"
      >
        <Input {...register("image_path")} placeholder="/images/start.png" />
      </Field>

      <Field
        label="Background Color"
        helperText="Background color (e.g., black, gray, #000000)"
      >
        <Input {...register("background_color")} placeholder="black" />
      </Field>
    </VStack>
  )
}
