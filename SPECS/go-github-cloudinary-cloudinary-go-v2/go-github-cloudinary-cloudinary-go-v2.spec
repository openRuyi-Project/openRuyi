# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           cloudinary-go
%define go_import_path  github.com/cloudinary/cloudinary-go/v2

Name:           go-github-cloudinary-cloudinary-go-v2
Version:        2.16.1
Release:        %autorelease
Summary:        Cloudinary API client for Go
License:        MIT
URL:            https://github.com/cloudinary/cloudinary-go
#!RemoteAsset:  sha256:156708d8f182e0eb13278a257bf17e478eaa823fe09688dfc3aa260f089736bf
Source0:        https://github.com/cloudinary/cloudinary-go/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules
# These entries call live Cloudinary services; mocked API acceptance and local tests remain enabled.
BuildOption(check):  -skip '^(TestAdmin_AddMetadataField|TestAdmin_AddMetadataFields|TestAdmin_DeleteDataSourceEntries|TestAdmin_DeleteMetadataField|TestAdmin_GetConfig|TestAdmin_ListMetadataFields|TestAdmin_MetadataFieldByFieldID|TestAdmin_MetadataFieldsCleanup|TestAdmin_Ping|TestAdmin_ReorderMetadataFields|TestAdmin_ReorderMetadataFieldsDatasource|TestAdmin_RestoreMetadataFieldDataSource|TestAdmin_Tags|TestAdmin_UpdateMetadataField|TestAdmin_UpdateMetadataFieldDataSource|TestAdmin_Usage|TestAdmin_UsageYesterday|TestAsset_Asset|TestAsset_AssetByAssetID|TestAsset_UpdateAsset|TestAssets_AssetTypes|TestAssets_Assets|TestAssets_AssetsByAssetFolder|TestAssets_AssetsByIDs|TestAssets_AssetsFields|TestAssets_DeleteAssets|TestAssets_RestoreAssets|TestAssets_VisualSearchImageFile|TestCloudinary_Admin|TestCloudinary_Upload|TestFolders_CreateFolder|TestFolders_DeleteFolder|TestFolders_RenameFolder|TestFolders_RootFolders|TestFolders_SubFolders|TestSearchFolders_SearchQuery|TestSearch_SearchQuery|TestStreamingProfiles_Create|TestStreamingProfiles_Delete|TestStreamingProfiles_Get|TestStreamingProfiles_List|TestStreamingProfiles_Update|TestTransformations_Create|TestTransformations_Delete|TestTransformations_Get|TestTransformations_List|TestTransformations_Update|TestTriggers_CreateTrigger|TestTriggers_DeleteTrigger|TestTriggers_ListTriggers|TestTriggers_UpdateTrigger|TestUploadMappings_Create|TestUploadMappings_Delete|TestUploadMappings_Get|TestUploadMappings_List|TestUploadMappings_Update|TestUploadPresets_Create|TestUploadPresets_Delete|TestUploadPresets_Get|TestUploadPresets_List|TestUploadPresets_Update|TestUploader_Context|TestUploader_CreateZip|TestUploader_DownloadFolder|TestUploader_DownloadZipURL|TestUploader_Edit|TestUploader_Explicit|TestUploader_Explode|TestUploader_GenerateSprite|TestUploader_Multi|TestUploader_Tag|TestUploader_Text|TestUploader_UpdateMetadata|TestUploader_UploadAuthenticated|TestUploader_UploadBase64Image|TestUploader_UploadIOReader|TestUploader_UploadLargeFile|TestUploader_UploadLocalPath|TestUploader_UploadURL|TestUploader_UploadVideoURL|TestUploader_UploadWithAccessControl|TestUploader_UploadWithContext|TestUploader_UploadWithMetadata|TestUploader_UploadWithResponsiveBreakpoints)$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/creasty/defaults)
BuildRequires:  go(github.com/davecgh/go-spew)
BuildRequires:  go(github.com/emirpasic/gods)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/gorilla/schema)
BuildRequires:  go(github.com/pmezard/go-difflib)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(gopkg.in/yaml.v3)

Provides:       go(%{go_import_path}) = %{version}

%description
This SDK provides Go interfaces for Cloudinary asset uploads,
transformations, delivery URLs, and administration APIs.

%prep -a
# Generated API sources are included; omit the development code generator.
rm -rf gen

%check -p
# Use the upstream fixture credentials for local configuration and URL tests.
export CLOUDINARY_URL="cloudinary://key:secret@test123"

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
