# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: wangyf0611 <wangyufeng@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond tests 1

Name:           ceph-csi
Version:        3.18.2
Release:        %autorelease
Summary:        Container Storage Interface driver for Ceph
License:        Apache-2.0
URL:            https://github.com/ceph/ceph-csi
#!RemoteAsset:  sha256:66956ce93b8bb545f9a4f236febaf6127a69236362cb5081bedeb14478460e5f
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz

BuildRequires:  ceph-devel
BuildRequires:  go >= 1.26.4
BuildRequires:  go-rpm-macros

Requires:       ceph-common
Requires:       e2fsprogs

Recommends:     kubernetes

%description
Ceph-CSI provides Container Storage Interface drivers for Ceph RBD, CephFS,
NFS, and NVMe-oF backends. This package installs the cephcsi binary and the
upstream Kubernetes deployment manifests.

%prep
%autosetup -n %{name}-%{version}

%build
export CGO_ENABLED=1
export GO111MODULE=on
export GOFLAGS="-mod=vendor -trimpath -modcacherw"
export GOTOOLCHAIN=local
export GOCACHE=%{_builddir}/go-build-cache

%__go build %{go_build_flags_default} \
    -tags=tentacle,ceph_preview \
    -ldflags "-X github.com/ceph/ceph-csi/internal/util.GitCommit=openruyi -X github.com/ceph/ceph-csi/internal/util.DriverVersion=v%{version}" \
    -o cephcsi ./cmd/

%install
install -Dpm0755 cephcsi %{buildroot}%{_bindir}/cephcsi

data=%{buildroot}%{_datadir}/kubernetes/%{name}
install -d "$data"
cp -a --parents deploy examples/rbd \
    docs/cephfs/deploy.md docs/rbd/deploy.md docs/snap-clone.md \
    examples/kms/vault/vault.yaml examples/kms/vault/kms-config.yaml \
    examples/kms/vault/csi-vaulttokenreview-rbac.yaml "$data/"

%check
%if %{with tests}
export GOFLAGS="-mod=vendor"
export GOTOOLCHAIN=local
CGO_ENABLED=1 %{__go} test -short -tags=tentacle,ceph_preview \
    ./internal/... ./pkg/...
%{buildroot}%{_bindir}/cephcsi --version
%{buildroot}%{_bindir}/cephcsi --help >/dev/null
%endif

%files
%doc README.md PendingReleaseNotes.md vendor/modules.txt
%license LICENSE
%{_bindir}/cephcsi
%{_datadir}/kubernetes/%{name}

%changelog
%autochangelog
