import Data.List (findIndex)
import Data.Maybe (fromMaybe)

nextState (currIdx, totalSteps) currentOperation = do
    let steps = "roygbv"
    let opIdx = fromMaybe 0 (findIndex (== currentOperation) steps)
    let newTotalSteps = totalSteps + if opIdx < currIdx then
            6 + (opIdx - currIdx)
        else if opIdx == currIdx then
            6
        else
            opIdx - currIdx
    (opIdx, newTotalSteps)

main :: IO ()
main = do
    program <- readFile "2.txt"
    print $ snd $ foldl' nextState (0, 0) $ head $ lines program
