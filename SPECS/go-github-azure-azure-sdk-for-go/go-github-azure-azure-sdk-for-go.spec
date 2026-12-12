# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: yihong <yihong.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           azure-sdk-for-go
%define go_import_path  github.com/Azure/azure-sdk-for-go

# Each selected module is installed from its own upstream tag. The RPM version
# identifies the aggregate snapshot. Blob 1.8.2 requires armstorage 1.8.1.
# Core, identity, internal, and Blob modules follow the rclone v1.76.1 pins.
# ARM modules also serve Prometheus and MinIO; Source7..8 are KES 0.24.0
# Key Vault dependencies.
# Source9..10 supply the table and queue clients required by Azure Kusto.
# Source11..12 provide the File Storage client and storage internals pinned
# by rclone v1.76.1.
%define ver_azcore      1.23.3
%define ver_azidentity  1.15.0
%define ver_internal    1.13.0
%define ver_armcompute  5.7.0
%define ver_armnetwork  4.3.0
%define ver_azblob      1.8.2
%define ver_armstorage  1.8.1
%define ver_azsecrets   1.1.0
%define ver_kv_internal 1.0.1
%define ver_aztables    1.4.1
%define ver_azqueue     1.0.1
%define ver_azfile      1.7.1
%define ver_storage_internal 0.1.0

# Source archive top-level directory names (github archive layout).
%define dir_azcore      azure-sdk-for-go-sdk-azcore-v%{ver_azcore}
%define dir_azidentity  azure-sdk-for-go-sdk-azidentity-v%{ver_azidentity}
%define dir_internal    azure-sdk-for-go-sdk-internal-v%{ver_internal}
%define dir_armcompute  azure-sdk-for-go-sdk-resourcemanager-compute-armcompute-v%{ver_armcompute}
%define dir_armnetwork  azure-sdk-for-go-sdk-resourcemanager-network-armnetwork-v%{ver_armnetwork}
%define dir_azblob      azure-sdk-for-go-sdk-storage-azblob-v%{ver_azblob}
%define dir_armstorage  azure-sdk-for-go-sdk-resourcemanager-storage-armstorage-v%{ver_armstorage}
%define dir_azsecrets   azure-sdk-for-go-sdk-security-keyvault-azsecrets-v%{ver_azsecrets}
%define dir_kv_internal azure-sdk-for-go-sdk-security-keyvault-internal-v%{ver_kv_internal}
%define dir_aztables    azure-sdk-for-go-sdk-data-aztables-v%{ver_aztables}
%define dir_azqueue     azure-sdk-for-go-sdk-storage-azqueue-v%{ver_azqueue}
%define dir_azfile      azure-sdk-for-go-sdk-storage-azfile-v%{ver_azfile}
%define dir_storage_internal azure-sdk-for-go-sdk-storage-internal-v%{ver_storage_internal}

Name:           go-github-azure-azure-sdk-for-go
Version:        20261212
Release:        %autorelease
Summary:        Azure SDK for Go (core, identity, ARM, storage, Key Vault)
License:        MIT
URL:            https://github.com/Azure/azure-sdk-for-go
#!RemoteAsset:  sha256:2565a8fad86f775f01368fc326ae3c4451ca3a541f566ec2781818ef95e53671
Source0:        https://github.com/Azure/azure-sdk-for-go/archive/refs/tags/sdk/azcore/v%{ver_azcore}.tar.gz#/%{_name}-azcore-%{ver_azcore}.tar.gz
#!RemoteAsset:  sha256:d538a082bef559fd4f3260b833579a7d2fb18e19e5fbe26d80b31991c70977a7
Source1:        https://github.com/Azure/azure-sdk-for-go/archive/refs/tags/sdk/azidentity/v%{ver_azidentity}.tar.gz#/%{_name}-azidentity-%{ver_azidentity}.tar.gz
#!RemoteAsset:  sha256:32e1e01b6e79461a3a4ac1b717681723befc5c1c4d0ae17da7076583d7dcb793
Source2:        https://github.com/Azure/azure-sdk-for-go/archive/refs/tags/sdk/internal/v%{ver_internal}.tar.gz#/%{_name}-internal-%{ver_internal}.tar.gz
#!RemoteAsset:  sha256:501e12439c6ada29083a2ba4b61c06392190c1265ecad93435e575ef6bbcb8a1
Source3:        https://github.com/Azure/azure-sdk-for-go/archive/refs/tags/sdk/resourcemanager/compute/armcompute/v%{ver_armcompute}.tar.gz#/%{_name}-armcompute-%{ver_armcompute}.tar.gz
#!RemoteAsset:  sha256:12f987760f5672ad6a188620f1e93e77689a34cb047dfb8e2d4fe00d1814f98d
Source4:        https://github.com/Azure/azure-sdk-for-go/archive/refs/tags/sdk/resourcemanager/network/armnetwork/v%{ver_armnetwork}.tar.gz#/%{_name}-armnetwork-%{ver_armnetwork}.tar.gz
#!RemoteAsset:  sha256:3288f2faa2d601fa52a49bab29e7a5a26d93be4676da79469902e460547982fa
Source5:        https://github.com/Azure/azure-sdk-for-go/archive/refs/tags/sdk/storage/azblob/v%{ver_azblob}.tar.gz#/%{_name}-azblob-%{ver_azblob}.tar.gz
#!RemoteAsset:  sha256:f3e764676f1fd679f73945f919f9f5b739492ae4dd47c673bb9b4681ece4a32d
Source6:        https://github.com/Azure/azure-sdk-for-go/archive/refs/tags/sdk/resourcemanager/storage/armstorage/v%{ver_armstorage}.tar.gz#/%{_name}-armstorage-%{ver_armstorage}.tar.gz
#!RemoteAsset:  sha256:ffa8c82f223362b4e0ff1d293eae65cfa612535bffdda8d9994c5617e7909bfd
Source7:        https://github.com/Azure/azure-sdk-for-go/archive/refs/tags/sdk/security/keyvault/azsecrets/v%{ver_azsecrets}.tar.gz#/%{_name}-azsecrets-%{ver_azsecrets}.tar.gz
#!RemoteAsset:  sha256:e1138e95e79cdb7680df58360d91c0de5ca16342b95da572501ed3bec1f6c7d6
Source8:        https://github.com/Azure/azure-sdk-for-go/archive/refs/tags/sdk/security/keyvault/internal/v%{ver_kv_internal}.tar.gz#/%{_name}-kv-internal-%{ver_kv_internal}.tar.gz
#!RemoteAsset:  sha256:1fd405224bbe50748cf84ef068bc1414fb3f42e73a077a88883b87192a09e715
Source9:        https://github.com/Azure/azure-sdk-for-go/archive/refs/tags/sdk/data/aztables/v%{ver_aztables}.tar.gz#/%{_name}-aztables-%{ver_aztables}.tar.gz
#!RemoteAsset:  sha256:5400e1ee01ad0fa76dac0bdc5ef33298024e092cdeab15aad8a691526dbf1884
Source10:       https://github.com/Azure/azure-sdk-for-go/archive/refs/tags/sdk/storage/azqueue/v%{ver_azqueue}.tar.gz#/%{_name}-azqueue-%{ver_azqueue}.tar.gz
#!RemoteAsset:  sha256:544e3b4a8aa4b54a8c57e5effe77433223629f99dc0c62e92cf56188edbc0cef
Source11:       https://github.com/Azure/azure-sdk-for-go/archive/refs/tags/sdk/storage/azfile/v%{ver_azfile}.tar.gz#/%{_name}-azfile-%{ver_azfile}.tar.gz
#!RemoteAsset:  sha256:fe58757084d828039f7837e8226f9bd9b32bd9a27f58a05e2019f11ae612b726
Source12:       https://github.com/Azure/azure-sdk-for-go/archive/refs/tags/sdk/storage/internal/v%{ver_storage_internal}.tar.gz#/%{_name}-storage-internal-%{ver_storage_internal}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# azidentity: avoid archive-incompatible test proxy setup
Patch2000:      2000-disable-azidentity-test-proxy.patch
# tests: separate offline azsecrets tests from the live proxy harness
Patch2001:      2001-separate-azsecrets-offline-tests.patch
# aztables: allow offline tests without starting the recording proxy.
Patch2002:      2002-allow-aztables-offline-tests.patch
# Accept experiment suffixes in Go runtime version strings.
Patch2003:      2003-accept-go-experiment-version-suffix.patch
# Check the error contract when no recording proxy binary is published.
Patch2004:      2004-test-unsupported-recording-proxy-architectures.patch

# Keep the existing azidentity test-proxy adaptation.
# Run azsecrets offline tests without starting Azure's recording proxy.
# Execute Tables offline tests without its external recording proxy.

%global go_submodules %{expand:
%{go_import_path}/sdk/azcore %{ver_azcore}
%{go_import_path}/sdk/azidentity %{ver_azidentity}
%{go_import_path}/sdk/data/aztables %{ver_aztables}
%{go_import_path}/sdk/internal %{ver_internal}
%{go_import_path}/sdk/resourcemanager/compute/armcompute/v5 %{ver_armcompute}
%{go_import_path}/sdk/resourcemanager/network/armnetwork/v4 %{ver_armnetwork}
%{go_import_path}/sdk/resourcemanager/storage/armstorage %{ver_armstorage}
%{go_import_path}/sdk/security/keyvault/azsecrets %{ver_azsecrets}
%{go_import_path}/sdk/security/keyvault/internal %{ver_kv_internal}
%{go_import_path}/sdk/storage/azblob %{ver_azblob}
%{go_import_path}/sdk/storage/azfile %{ver_azfile}
%{go_import_path}/sdk/storage/azqueue %{ver_azqueue}
%{go_import_path}/sdk/storage/internal %{ver_storage_internal}
}

BuildRequires:  go
BuildRequires:  go-rpm-macros >= 0.4
BuildRequires:  go(github.com/AzureAD/microsoft-authentication-library-for-go)
BuildRequires:  go(github.com/apache/arrow-go/v18)
BuildRequires:  go(github.com/golang-jwt/jwt/v5)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/text)

Provides:       go(github.com/Azure/azure-sdk-for-go) = %{version}
# azcore v%{ver_azcore}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/azcore) = %{ver_azcore}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/azcore/arm) = %{ver_azcore}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/azcore/arm/internal/resource) = %{ver_azcore}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/azcore/arm/policy) = %{ver_azcore}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/azcore/arm/runtime) = %{ver_azcore}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/azcore/cloud) = %{ver_azcore}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/azcore/internal/exported) = %{ver_azcore}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/azcore/internal/log) = %{ver_azcore}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/azcore/internal/pollers) = %{ver_azcore}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/azcore/internal/pollers/async) = %{ver_azcore}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/azcore/internal/pollers/body) = %{ver_azcore}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/azcore/internal/pollers/fake) = %{ver_azcore}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/azcore/internal/pollers/loc) = %{ver_azcore}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/azcore/internal/pollers/op) = %{ver_azcore}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/azcore/internal/shared) = %{ver_azcore}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/azcore/log) = %{ver_azcore}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/azcore/policy) = %{ver_azcore}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/azcore/runtime) = %{ver_azcore}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/azcore/streaming) = %{ver_azcore}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/azcore/to) = %{ver_azcore}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/azcore/tracing) = %{ver_azcore}
# azidentity v%{ver_azidentity}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/azidentity) = %{ver_azidentity}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/azidentity/internal) = %{ver_azidentity}
# internal v%{ver_internal}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/internal) = %{ver_internal}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/internal/diag) = %{ver_internal}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/internal/errorinfo) = %{ver_internal}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/internal/exported) = %{ver_internal}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/internal/log) = %{ver_internal}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/internal/poller) = %{ver_internal}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/internal/temporal) = %{ver_internal}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/internal/uuid) = %{ver_internal}
# armcompute v%{ver_armcompute}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/resourcemanager/compute/armcompute/v5) = %{ver_armcompute}
# armnetwork v%{ver_armnetwork}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/resourcemanager/network/armnetwork/v4) = %{ver_armnetwork}
# azblob v%{ver_azblob}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/storage/azblob) = %{ver_azblob}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/storage/azblob/appendblob) = %{ver_azblob}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/storage/azblob/blob) = %{ver_azblob}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/storage/azblob/bloberror) = %{ver_azblob}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/storage/azblob/blockblob) = %{ver_azblob}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/storage/azblob/container) = %{ver_azblob}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/storage/azblob/lease) = %{ver_azblob}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/storage/azblob/pageblob) = %{ver_azblob}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/storage/azblob/sas) = %{ver_azblob}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/storage/azblob/service) = %{ver_azblob}
# armstorage v%{ver_armstorage}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/resourcemanager/storage/armstorage) = %{ver_armstorage}
# aztables v%{ver_aztables}; azqueue v%{ver_azqueue}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/data/aztables) = %{ver_aztables}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/storage/azqueue) = %{ver_azqueue}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/storage/azfile) = %{ver_azfile}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/storage/internal) = %{ver_storage_internal}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/security/keyvault/azsecrets) = %{ver_azsecrets}
Provides:       go(github.com/Azure/azure-sdk-for-go/sdk/security/keyvault/internal) = %{ver_kv_internal}

Requires:       go(github.com/AzureAD/microsoft-authentication-library-for-go)
Requires:       go(github.com/apache/arrow-go/v18)
Requires:       go(github.com/golang-jwt/jwt/v5)
Requires:       go(github.com/google/uuid)
Requires:       go(golang.org/x/crypto)
Requires:       go(golang.org/x/net)
Requires:       go(golang.org/x/text)

%description
The Azure SDK for Go provides typed clients for Azure services. This
package bundles the sub-modules required by Prometheus' Azure service
discovery (azcore, azidentity, internal, armcompute/v5, armnetwork/v4)
and by MinIO, KES, Kusto, and rclone, including Blob, File, Queue, Table,
and Key Vault clients.
Each sub-module is installed under its GOPATH import path.

%prep
# Unpack the independently versioned module archives side by side.
%setup -q -c -T -a 0
%setup -q -D -T -a 1
%setup -q -D -T -a 2
%setup -q -D -T -a 3
%setup -q -D -T -a 4
%setup -q -D -T -a 5
%setup -q -D -T -a 6
%setup -q -D -T -a 7
%setup -q -D -T -a 8
%setup -q -D -T -a 9
%setup -q -D -T -a 10
%setup -q -D -T -a 11
%setup -q -D -T -a 12
%patch -P 2000 -p1 -d %{dir_azidentity}
%patch -P 2001 -p1 -d %{dir_azsecrets}
%patch -P 2002 -p1 -d %{dir_aztables}
%patch -P 2003 -p1 -d %{dir_internal}
%patch -P 2004 -p1 -d %{dir_internal}
# azidentity/cache is an independently versioned optional module. Prometheus
# does not import it, so do not ship the arbitrary cache snapshot contained in
# the azidentity tag archive or compile examples that require that module.
rm -rf %{dir_azidentity}/sdk/azidentity/cache
rm -f %{dir_azidentity}/sdk/azidentity/example_persistent_cache_*_test.go
# Resource-manager live tests require the separately versioned internal testutil
# module and real Azure credentials; neither is part of the reusable clients.
find %{dir_armcompute}/sdk/resourcemanager/compute/armcompute \
    -name '*_live_test.go' -delete
find %{dir_armnetwork}/sdk/resourcemanager/network/armnetwork \
    -name '*_live_test.go' -delete
find %{dir_armstorage}/sdk/resourcemanager/storage/armstorage \
    -name '*_live_test.go' -delete
rm -f %{dir_armstorage}/sdk/resourcemanager/storage/armstorage/utils_test.go

%install
# Install each sub-module subtree into its GOPATH/src import path. The
# major-version suffix (/v5, /v4) is a Go import-path convention that
# has no physical directory upstream, so it is created here.
install -d %{buildroot}%{go_sys_gopath}/%{go_import_path}/sdk
cp -a %{dir_azcore}/sdk/azcore         %{buildroot}%{go_sys_gopath}/%{go_import_path}/sdk/azcore
cp -a %{dir_azidentity}/sdk/azidentity %{buildroot}%{go_sys_gopath}/%{go_import_path}/sdk/azidentity
cp -a %{dir_internal}/sdk/internal     %{buildroot}%{go_sys_gopath}/%{go_import_path}/sdk/internal
install -d %{buildroot}%{go_sys_gopath}/%{go_import_path}/sdk/resourcemanager/compute/armcompute
cp -a %{dir_armcompute}/sdk/resourcemanager/compute/armcompute/. \
      %{buildroot}%{go_sys_gopath}/%{go_import_path}/sdk/resourcemanager/compute/armcompute/v5
install -d %{buildroot}%{go_sys_gopath}/%{go_import_path}/sdk/resourcemanager/network/armnetwork
cp -a %{dir_armnetwork}/sdk/resourcemanager/network/armnetwork/. \
      %{buildroot}%{go_sys_gopath}/%{go_import_path}/sdk/resourcemanager/network/armnetwork/v4
install -d %{buildroot}%{go_sys_gopath}/%{go_import_path}/sdk/storage
cp -a %{dir_azblob}/sdk/storage/azblob \
      %{buildroot}%{go_sys_gopath}/%{go_import_path}/sdk/storage/azblob
install -d %{buildroot}%{go_sys_gopath}/%{go_import_path}/sdk/resourcemanager/storage
cp -a %{dir_armstorage}/sdk/resourcemanager/storage/armstorage \
      %{buildroot}%{go_sys_gopath}/%{go_import_path}/sdk/resourcemanager/storage/armstorage
install -d %{buildroot}%{go_sys_gopath}/%{go_import_path}/sdk/data
cp -a %{dir_aztables}/sdk/data/aztables \
      %{buildroot}%{go_sys_gopath}/%{go_import_path}/sdk/data/aztables
# Install the stable v1 queue module at its canonical import path.
cp -a %{dir_azqueue}/sdk/storage/azqueue \
      %{buildroot}%{go_sys_gopath}/%{go_import_path}/sdk/storage/azqueue
cp -a %{dir_azfile}/sdk/storage/azfile \
      %{buildroot}%{go_sys_gopath}/%{go_import_path}/sdk/storage/azfile
cp -a %{dir_storage_internal}/sdk/storage/internal \
      %{buildroot}%{go_sys_gopath}/%{go_import_path}/sdk/storage/internal

install -d %{buildroot}%{go_sys_gopath}/%{go_import_path}/sdk/security/keyvault
cp -a %{dir_azsecrets}/sdk/security/keyvault/azsecrets %{buildroot}%{go_sys_gopath}/%{go_import_path}/sdk/security/keyvault/azsecrets
cp -a %{dir_kv_internal}/sdk/security/keyvault/internal %{buildroot}%{go_sys_gopath}/%{go_import_path}/sdk/security/keyvault/internal

%go_generate_provides -i %{go_import_path} -v %{version}

%check
# Match the Go 1.25 module default for the mock server wildcard routes.
export GODEBUG=httpmuxgo121=0
%{go_common}
export OPENRUYI_AZURE_OFFLINE=1
azure_modules=(
    sdk/azcore
    sdk/azidentity
    sdk/internal
    sdk/resourcemanager/compute/armcompute/v5
    sdk/resourcemanager/network/armnetwork/v4
    sdk/resourcemanager/storage/armstorage
    sdk/storage/azblob
    sdk/security/keyvault/azsecrets
    sdk/security/keyvault/internal
    sdk/data/aztables
    sdk/storage/azqueue
    sdk/storage/azfile
    sdk/storage/internal
)
# Assemble the complete selected modules before testing their internal imports.
for azure_module in "${azure_modules[@]}"; do
    azure_source="%{buildroot}%{go_sys_gopath}/%{go_import_path}/$azure_module"
    azure_destination="%{_builddir}/go/src/%{go_import_path}/$azure_module"
    mkdir -p "$azure_destination"
    cp -a "$azure_source/." "$azure_destination/"
done
for azure_module in "${azure_modules[@]}"; do
    azure_test_options=()
    case "$azure_module" in
        sdk/azidentity)
            # These entries authenticate against Azure or its recording proxy.
            azure_test_options+=(-skip 'Live$|^TestWorkloadIdentityCredential_Recorded$|^TestClientCertificateCredential_Regional$|^TestUserAuthentication$/^Authenticate_Live_')
            ;;
        sdk/internal)
            # These tests download/start Azure's external recording proxy.
            # Keep mock-server and archive path-traversal checks enabled.
            azure_test_options+=(-skip '^(TestRecordingHTTPClient_Do|TestMatchers|TestRecording|TestRecordingSanitizer)$|^TestServer$/^TestEnsureTestProxyInstalled$')
            ;;
        sdk/data/aztables)
            # These entries call the recording harness; retain offline SAS,
            # parsing, constructor, and serialization tests.
            azure_test_options+=(-skip '^(TestAddBasicEntity|TestAddComplexEntity|TestAddEntity|TestBatchAdd|TestBatchComplex|TestBatchError|TestBatchErrorHandleResponse|TestBatchInsert|TestBatchMixed|TestContinuationTokens|TestContinuationTokensFilters|TestCreateTable|TestCreateTableFromService|TestDeleteEntity|TestDeleteEntityWithETag|TestEdmMarshalling|TestEntityQuotes|TestEntityUnicode|TestGetProperties|TestGetStatistics|TestInsertEntity|TestInsertEntityTwice|TestInvalidEntity|TestListTables|TestMergeEntity|TestMergeEntityDoesNotExist|TestQueryComplexEntity|TestQuerySimpleEntity|TestQueryTable|TestRetentionTooLong|TestSASClient|TestSASClientReadOnly|TestSASCosmosClientReadOnly|TestSASServiceClient|TestServiceErrors|TestServiceErrorsServiceClient|TestSetAccessPolicy|TestSetCors|TestSetEmptyAccessPolicy|TestSetHoursMetrics|TestSetInvalidAccessPolicy|TestSetLogging|TestSetMinuteMetrics|TestSetMultipleAccessPolicies|TestSetNullAccessPolicy|TestSetTooManyAccessPolicies|TestSetTooManyCors)$')
            ;;
        sdk/storage/azblob|sdk/storage/azqueue|sdk/storage/azfile)
            # The Test entry point runs suites requiring Azure's test proxy.
            # Other named unit tests and all internal packages remain enabled.
            azure_test_options+=(-skip '^Test$')
            ;;
    esac
    ( cd "%{_builddir}/go/src/%{go_import_path}/$azure_module" &&
      %__go test %{go_test_flags_default} -timeout=10m "${azure_test_options[@]}" ./... )
done

%files
%doc %{dir_azcore}/sdk/azcore/README.md
%license %{dir_azcore}/sdk/azcore/LICENSE.txt
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
