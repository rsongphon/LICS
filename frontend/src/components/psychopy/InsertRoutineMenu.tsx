import React, { useState } from 'react';
import {
    MenuRoot,
    MenuTrigger,
    MenuContent,
    MenuItem,
    Button,
    Box,
} from "@chakra-ui/react";
import { useBuilderStore } from '../../stores/builderStore';
import {
    DialogRoot,
    DialogContent,
    DialogHeader,
    DialogTitle,
    DialogBody,
    DialogFooter,
    DialogActionTrigger,
    DialogCloseTrigger,
} from "../../components/ui/dialog"

interface InsertRoutineMenuProps {
    onInsert: (routineName: string, isNew: boolean) => void;
}

export const InsertRoutineMenu: React.FC<InsertRoutineMenuProps> = ({ onInsert }) => {
    const { experiment } = useBuilderStore();
    const [isDialogOpen, setIsDialogOpen] = useState(false);
    const [newRoutineName, setNewRoutineName] = useState('');

    const existingRoutines = experiment ? Object.keys(experiment.routines) : [];

    const handleNewRoutine = () => {
        if (newRoutineName.trim()) {
            onInsert(newRoutineName, true);
            setIsDialogOpen(false);
            setNewRoutineName('');
        }
    };

    return (
        <>
            <MenuRoot>
                <MenuTrigger asChild>
                    <Button
                        size="xs"
                        variant="solid"
                        colorPalette="red"
                        h="100%"
                        borderRadius="md"
                        px={2}
                        fontSize="xs"
                    >
                        Insert Routine
                    </Button>
                </MenuTrigger>
                <MenuContent>
                    <MenuItem
                        value="new"
                        onClick={() => setIsDialogOpen(true)}
                        fontWeight="bold"
                    >
                        (new)
                    </MenuItem>
                    {existingRoutines.map((routine) => (
                        <MenuItem
                            key={routine}
                            value={routine}
                            onClick={() => onInsert(routine, false)}
                        >
                            {routine}
                        </MenuItem>
                    ))}
                </MenuContent>
            </MenuRoot>

            <DialogRoot open={isDialogOpen} onOpenChange={(e) => setIsDialogOpen(e.open)}>
                <DialogContent>
                    <DialogHeader>
                        <DialogTitle>New Routine</DialogTitle>
                    </DialogHeader>
                    <DialogBody>
                        <Box>
                            <label style={{ display: 'block', marginBottom: '8px' }}>Name:</label>
                            <input
                                value={newRoutineName}
                                onChange={(e) => setNewRoutineName(e.target.value)}
                                style={{
                                    width: '100%',
                                    padding: '8px',
                                    border: '1px solid #ccc',
                                    borderRadius: '4px'
                                }}
                                autoFocus
                                onKeyDown={(e) => {
                                    if (e.key === 'Enter') handleNewRoutine();
                                }}
                            />
                        </Box>
                    </DialogBody>
                    <DialogFooter>
                        <DialogActionTrigger asChild>
                            <Button variant="outline">Cancel</Button>
                        </DialogActionTrigger>
                        <Button onClick={handleNewRoutine}>Create</Button>
                    </DialogFooter>
                    <DialogCloseTrigger />
                </DialogContent>
            </DialogRoot>
        </>
    );
};
