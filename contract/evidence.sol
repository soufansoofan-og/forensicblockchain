// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract EvidenceRecord {

    struct Evidence {
        uint id;
        string title;
        string details;
        string fileHash;   // Store IPFS CID or SHA256 hash
        string date;
        uint caseId;
        uint officerId;    // Only store officer ID
        // Removed officerName
    }

    Evidence[] public evidences;

    // Add new evidence
    function addEvidence(
        string memory _title,
        string memory _details,
        string memory _fileHash,
        string memory _date,
        uint _caseId,
        uint _officerId
    ) public returns (uint) {

        uint newId = evidences.length + 1;

        evidences.push(
            Evidence(
                newId,
                _title,
                _details,
                _fileHash,
                _date,
                _caseId,
                _officerId
            )
        );

        return newId;
    }

    // Get evidence by ID
    function getEvidence(uint _id) public view returns (
        uint,
        string memory,
        string memory,
        string memory,
        string memory,
        uint,
        uint
    ) {
        Evidence memory e = evidences[_id - 1];
        return (
            e.id,
            e.title,
            e.details,
            e.fileHash,
            e.date,
            e.caseId,
            e.officerId
        );
    }

    // Get total evidences
    function getTotalEvidences() public view returns (uint) {
        return evidences.length;
    }
}