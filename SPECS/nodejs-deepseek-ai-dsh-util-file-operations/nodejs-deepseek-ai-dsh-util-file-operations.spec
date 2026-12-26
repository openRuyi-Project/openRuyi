# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-util-file-operations
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        The FileSystem file-operation rules as one self-contained function over a machine's node:fs, plus the FileSystem methods built on it
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:37984f7767c960e3a33252213388f91f03720670aa27420b90916a1cc4a030af
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-util-file-operations/-/dsh-util-file-operations-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-util-file-operations) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-fs-patch) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-fs) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-fs-patch) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-fs) = 0.3.0-rc.5

%description
The FileSystem file-operation rules as one self-contained function over a machine's node:fs, plus the FileSystem methods built on it

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-util-file-operations/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-util-file-operations/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-util-file-operations

%changelog
%autochangelog
