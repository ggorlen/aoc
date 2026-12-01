import qualified Data.Map.Strict as Map
import Data.List

main :: IO ()
main = do
    contents <- readFile "1.txt"
    let nums = map (\x -> read x :: Int) $ lines contents
    let counter = Map.empty :: Map.Map Int Int
    let counts = foldl (\acc n -> Map.insertWith (+) n 1 acc) counter nums
    print $ foldl' (\a e -> a * (fst e)) 1 $ take 3 $ sortBy (\x y -> compare (snd y) (snd x)) $ Map.toList counts
    print $ foldl' (\a e -> a * (fst e)) 1 $ take 3 $ sortBy (\x y -> compare (snd x) (snd y)) $ Map.toList counts
