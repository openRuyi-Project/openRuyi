# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-session-format
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Streaming adjacent Session format migration machinery
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:d4b715766c945867b0317694349c39943f5e5f0a89df0009f254fff99f933506
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-session-format/-/dsh-session-format-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-session-format) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-util-values) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-util-values) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Streaming adjacent Session format migration machinery

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-session-format/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-session-format/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-session-format

%changelog
%autochangelog
